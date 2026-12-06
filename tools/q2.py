"""Question 2 ("The Model as Student"): records, validation, diversity, build.

One record per candidate question, ``q2/items/dNNN.md`` (draft number; never
reused). A record moves through these statuses:

    draft     question being written; reference answer and verifier in progress
    sent      the exact question text was frozen and sent single-shot to a model
    answered  the model's verbatim response is stored in ``q2/raw/dNNN.md``
    accepted  graded correct against our verified reference answer; has a
              permanent submission id ``Q2-NNN`` (sequential, never renumbered)
    rejected  graded incorrect or malformed; never submitted (a Q3 candidate
              if the model was wrong on a well-formed question)

Auto-grading is restricted to certified scalar and boolean Q2 replies.
Reviewers record well-formedness judgments and their supporting reviews.
"""

from __future__ import annotations

import hashlib
import os
import re
from collections import Counter
from contextlib import contextmanager
from dataclasses import dataclass, field
from itertools import product
from pathlib import Path
from typing import Any

import yaml

from tools import evidence, schema
from tools.paths import RepoPaths
from tools.q1 import read_entry, write_entry
from tools.schema import Entry, Issue

# withdrawn: was accepted, then removed from the submitted set (e.g. near-duplicate cluster).
STATUSES = ("draft", "sent", "answered", "accepted", "rejected", "withdrawn")
SECTIONS = ("Question", "Reference Answer", "Model Answer", "Grading")
AXES: dict[str, tuple[str, ...]] = {
    "A": tuple(f"A{i}" for i in range(1, 11)),
    "B": tuple(f"B{i}" for i in range(1, 7)),
    "C": ("C1", "C2", "C3"),
    "D": ("D1", "D2", "D3", "D4"),
}
WELLFORMED_KEYS = (
    "a_course",
    "b_self_contained",
    "c_unique_answer",
    "d_form_stated",
    "e_text_only",
)
CHECK_RESULTS = ("pass", "fail", None)
META_KEYS = (
    "draft",
    "submission_id",
    "status",
    "topic",
    "labels",
    "family",
    "wellformed",
    "verify_script",
    "single_shot",
    "grade",
    "solved_by",
    "accepted_hashes",
    "notes",
)
SINGLE_SHOT_KEYS = ("model", "version", "date", "prompt_sha256")
GRADE_KEYS = ("correct", "method", "graded_by")
DRAFT_RE = re.compile(r"d(\d{3})")
SUBMISSION_RE = re.compile(r"Q2-(\d{3})")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------
# Paths and configuration


def q2_dir(paths: RepoPaths) -> Path:
    return paths.root / paths.section


def items_dir(paths: RepoPaths) -> Path:
    return q2_dir(paths) / "items"


def raw_dir(paths: RepoPaths) -> Path:
    return q2_dir(paths) / "raw"


def item_file(paths: RepoPaths, draft: str) -> Path:
    return items_dir(paths) / f"{draft}.md"


def raw_file(paths: RepoPaths, draft: str) -> Path:
    return raw_dir(paths) / f"{draft}.md"


def prompt_file(paths: RepoPaths, draft: str) -> Path:
    return paths.build_dir / f"{paths.section}_prompts" / f"{draft}.txt"


class ConfigError(ValueError):
    pass


@dataclass(frozen=True)
class Q2Config:
    threshold: int
    target: int
    max_a_share: float
    max_b_share: float
    max_c_share: float
    min_c3_share: float
    min_a_labels: int
    min_d_labels: int
    max_dup_share: float
    max_cluster: int
    submission_limit: int | None = None


def load_config(paths: RepoPaths) -> Q2Config:
    path = paths.root / "config" / f"{paths.section}.yaml"
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise ConfigError(f"cannot read {paths.rel(path)}: {exc}") from None
    try:
        d = raw["diversity"]
        return Q2Config(
            submission_limit=raw.get("submission_limit"),
            threshold=int(raw["threshold"]),
            target=int(raw["target"]),
            max_a_share=float(d["max_a_share"]),
            max_b_share=float(d["max_b_share"]),
            max_c_share=float(d["max_c_share"]),
            min_c3_share=float(d["min_c3_share"]),
            min_a_labels=int(d["min_a_labels"]),
            min_d_labels=int(d["min_d_labels"]),
            max_dup_share=float(d["max_dup_share"]),
            max_cluster=int(d["max_cluster"]),
        )
    except (KeyError, TypeError, ValueError) as exc:
        raise ConfigError(f"{paths.rel(path)}: missing or invalid key {exc}") from None


# --------------------------------------------------------------------------
# Model-answer normalization (raw response -> submission-safe Markdown)

_DISPLAY_BRACKET = re.compile(r"\\\[(.+?)\\\]", re.DOTALL)
_INLINE_PAREN = re.compile(r"\\\((.+?)\\\)", re.DOTALL)
_ATX = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)[ \t#]*$")
_SETEXT = re.compile(r"^ {0,3}(?:=+|-+)[ \t]*$")


def normalize_answer(raw: str) -> str:
    """Purely mechanical rewrites that keep the model's words and math intact.

    * ``\\[ ... \\]`` display math becomes a ``$$`` block, ``\\( ... \\)`` becomes ``$...$``
    * ``$$ ... $$`` sharing a line with other text is split onto its own lines
    * Markdown headings become bold lines (headings would break the submission)
    * horizontal rules (``---`` lines) are dropped
    """
    text = raw.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    # Display blocks start on their own line. Drop the list marker that would be left alone.
    text = re.sub(r"(?m)^ {0,3}-[ \t]+(?=\\\[)", "", text)
    text = _DISPLAY_BRACKET.sub(lambda m: "\n$$\n" + m.group(1).strip() + "\n$$\n", text)
    text = _INLINE_PAREN.sub(lambda m: "$" + m.group(1).strip() + "$", text)
    out: list[str] = []
    for line in text.split("\n"):
        heading = _ATX.match(line)
        if heading:
            out.append(f"**{heading.group(1).strip('* ')}**")
            continue
        if _SETEXT.match(line) and line.strip().startswith("-") and len(line.strip()) >= 3:
            continue
        stripped = line.strip()
        if "$$" in stripped and stripped != "$$":
            parts = stripped.split("$$")
            pieces: list[str] = []
            for i, part in enumerate(parts):
                if part.strip():
                    pieces.append(part.strip())
                if i < len(parts) - 1:
                    pieces.append("$$")
            out.extend(pieces)
            continue
        out.append(line)
    collapsed = re.sub(r"\n{3,}", "\n\n", "\n".join(out))
    # Trailing whitespace is dropped because the record writer strips it from sections.
    return collapsed.rstrip().strip("\n")


# --------------------------------------------------------------------------
# Records


@dataclass
class Record:
    path: Path
    entry: Entry
    sections: dict[str, schema.Section]

    @property
    def meta(self) -> dict[str, Any]:
        return self.entry.meta

    def text(self, section: str) -> str:
        return self.sections[section].text if section in self.sections else ""


def record_sections(
    entry: Entry, rel: str
) -> tuple[dict[str, schema.Section] | None, list[Issue]]:
    preamble, sections = schema.split_sections(entry.body, entry.body_line)
    issues = []
    if preamble.text:
        issues.append(schema.error(rel, "text before `## Question` is not allowed"))
    titles = [s.title for s in sections]
    if titles != list(SECTIONS):
        found = ", ".join(f"`## {t}`" for t in titles) or "none"
        issues.append(
            schema.error(
                rel,
                "body must contain exactly `## Question`, `## Reference Answer`, "
                f"`## Model Answer`, `## Grading`, in that order (found: {found})",
            )
        )
        return None, issues
    return {s.title: s for s in sections}, issues


def accepted_hashes(paths: RepoPaths, rec: Record) -> dict[str, str]:
    script = paths.root / str(rec.meta.get("verify_script") or "")
    hashes = {
        "question": sha256_text(rec.text("Question")),
        "model_answer": sha256_text(rec.text("Model Answer")),
        "reference_answer": sha256_text(rec.text("Reference Answer")),
        "verify_script": (
            hashlib.sha256(script.read_bytes()).hexdigest() if script.is_file() else ""
        ),
    }
    if rec.meta.get("reviews") or rec.meta.get("generator"):
        import json
        hashes["certification"] = sha256_text(json.dumps(
            {key: rec.meta.get(key) for key in ("generator", "evidence", "reviews", "labels")},
            sort_keys=True))
    return hashes


def _format_issues(text: str, first_line: int, rel: str, field_name: str) -> list[Issue]:
    issues = []
    for issue in schema.check_final_answer(text, first_line, rel):
        msg = issue.message.replace("the Final Answer", f"the {field_name}").replace(
            "`### 1.N.<tier>`", "`### Q2-NNN`"
        )
        issues.append(Issue(issue.level, issue.path, f"{field_name}: {msg}", issue.line))
    return issues


def check_record(paths: RepoPaths, rec: Record) -> list[Issue]:
    rel = paths.rel(rec.path)
    m = rec.meta
    issues: list[Issue] = []
    err = lambda msg: issues.append(schema.error(rel, msg))  # noqa: E731

    keys = list(m)
    if keys != list(META_KEYS):
        missing = [k for k in META_KEYS if k not in m]
        extra = [k for k in m if k not in (*META_KEYS, "generator", "evidence", "reviews")]
        if missing or extra:
            err(f"frontmatter keys: missing {missing or 'none'}, unexpected {extra or 'none'}")
    stem = rec.path.stem
    if m.get("draft") != stem or not DRAFT_RE.fullmatch(stem):
        err(f"draft must be {stem!r} and look like d001")
    status = m.get("status")
    if status not in STATUSES:
        err(f"status must be one of {', '.join(STATUSES)}")
        return issues

    labels = m.get("labels") or {}
    for axis, allowed in AXES.items():
        if labels.get(axis) not in allowed:
            err(f"labels.{axis} must be one of {allowed[0]}..{allowed[-1]}")
    if not str(m.get("topic") or "").strip():
        err("topic is empty (it is printed in the submission's **Topic:** field)")
    if not str(m.get("family") or "").strip():
        err("family is empty (near-duplicate key, e.g. 'routh-gain-range')")

    wf = m.get("wellformed") or {}
    for k in WELLFORMED_KEYS:
        if wf.get(k) not in CHECK_RESULTS:
            err(f"wellformed.{k} must be pass, fail or null")

    question = rec.text("Question")
    if not question:
        err("Question section is empty")
    issues.extend(_format_issues(question, rec.sections["Question"].first_line, rel, "Question"))

    ss = m.get("single_shot") or {}
    grade = m.get("grade") or {}
    if status in ("sent", "answered", "accepted"):
        if ss.get("prompt_sha256") != sha256_text(question):
            err("Question text differs from what was sent (prompt_sha256 mismatch); "
                "a changed question must be sent again")
    if status in ("answered", "accepted", "rejected", "withdrawn") and ss.get("prompt_sha256"):
        for k in ("model", "version", "date"):
            if not ss.get(k):
                err(f"single_shot.{k} is required once a response is recorded")
        raw = raw_file(paths, stem)
        if not raw.is_file():
            err(f"raw response {paths.rel(raw)} is missing")
        else:
            expected = normalize_answer(raw.read_text(encoding="utf-8"))
            if rec.text("Model Answer") != expected:
                err("Model Answer is not the normalized raw response; never hand-edit it")
    answer = rec.text("Model Answer")
    if answer:
        issues.extend(
            _format_issues(answer, rec.sections["Model Answer"].first_line, rel, "Model Answer")
        )

    script_rel = m.get("verify_script")
    if script_rel and (paths.root / script_rel).is_file():
        try:
            script_problems = evidence.lint_script(evidence.script_path(paths, script_rel))
        except ValueError as exc:
            script_problems = [str(exc)]
        make = schema.error if status == "accepted" else schema.warning
        issues.extend(make(rel, f"verify script: {msg}") for msg in script_problems)

    if "generator" in m or "evidence" in m:
        from tools import gen
        try:
            hashes = gen.hashes(paths, rec)
            if m.get("evidence") and hashes != m["evidence"]:
                err("generator evidence is stale")
            if status == "accepted" and not m.get("evidence"):
                err("generated item needs bound evidence")
        except (KeyError, TypeError, OSError, ValueError) as exc:
            err(f"invalid generator evidence: {exc}")
    if paths.section == "q3" and rec.text("Reference Answer"):
        issues.extend(_format_issues(rec.text("Reference Answer"), 1, rel, "Correct Answer"))
    sid = m.get("submission_id")
    if status == "accepted":
        if paths.section == "q3":
            from tools.api_runner import baseline_versions
            if ss.get("version") not in baseline_versions(paths):
                err("recorded proxy version differs from the configured baseline-class model")
        if "reviews" in m or m.get("generator"):
            reviews = m.get("reviews") or {}
            if not all(str(reviews.get(key) or "").strip()
                       for key in ("red_team", "blind_second_model")):
                err("record the red-team review and blind second-model solve before acceptance")
        if not isinstance(sid, str) or not re.fullmatch(rf"{paths.section.upper()}-\d{{3}}", sid):
            err("accepted record needs submission_id like Q2-001")
        bad = [k for k in WELLFORMED_KEYS if wf.get(k) != "pass"]
        if bad:
            err(f"accepted record needs every well-formedness check = pass (not: {bad})")
        correct = grade.get("correct") is (paths.section == "q2")
        if not correct or not str(grade.get("method") or "").strip():
            err(f"accepted record needs grade.correct: {str(paths.section == 'q2').lower()} "
                "and a grade.method")
        if not rec.text("Reference Answer"):
            err("accepted record needs a Reference Answer")
        script = m.get("verify_script")
        if not script or not (paths.root / script).is_file():
            err("accepted record needs an existing verify_script")
        if m.get("accepted_hashes") != accepted_hashes(paths, rec):
            err("content changed after acceptance (accepted_hashes stale); re-grade and re-accept")
    elif sid is not None:
        err("only accepted records carry a submission_id")
    if status == "rejected" and grade.get("correct") is True and all(
        wf.get(k) == "pass" for k in WELLFORMED_KEYS
    ):
        issues.append(schema.warning(rel, "rejected although graded correct and well-formed"))
    return issues


@dataclass
class Scan:
    records: list[Record] = field(default_factory=list)
    issues: list[Issue] = field(default_factory=list)

    @property
    def errors(self) -> list[Issue]:
        return [i for i in self.issues if i.is_error]

    def accepted(self) -> list[Record]:
        recs = [r for r in self.records if r.meta.get("status") == "accepted"]
        return sorted(recs, key=lambda r: str(r.meta.get("submission_id")))


def scan(paths: RepoPaths) -> Scan:
    result = Scan()
    folder = items_dir(paths)
    for path in sorted(folder.glob("d*.md")) if folder.is_dir() else []:
        rel = paths.rel(path)
        entry, issues = read_entry(path, rel)
        result.issues.extend(issues)
        if entry is None:
            continue
        sections, sec_issues = record_sections(entry, rel)
        result.issues.extend(sec_issues)
        if sections is None:
            continue
        rec = Record(path, entry, sections)
        result.records.append(rec)
        result.issues.extend(check_record(paths, rec))
    ids = [r.meta.get("submission_id") for r in result.accepted()]
    expected = [f"{paths.section.upper()}-{i:03d}" for i in range(1, len(ids) + 1)]
    if ids != expected:
        result.issues.append(
            schema.error(
                f"{paths.section}/items",
                f"submission ids must run sequentially without gaps; found {ids}"
            )
        )
    by_generator: dict[str, list] = {}
    for r in result.records:
        g = r.meta.get("generator")
        if isinstance(g, dict) and "name" in g:
            by_generator.setdefault(g["name"], []).append(r)
    for recs in by_generator.values():
        # Several items per generator only as recorded re-emits (gen emit --reemit): one
        # original, each re-emit names exactly the earlier items, which are all rejected, and at
        # most one item is still open.
        if len(recs) < 2:
            continue
        status = {r.path.stem: r.meta["status"] for r in recs}
        ok = sum(not r.meta["generator"].get("reemit_of") for r in recs) == 1
        ok = ok and sum(s != "rejected" for s in status.values()) <= 1
        for r in recs:
            prior = r.meta["generator"].get("reemit_of")
            if prior:
                earlier = {s for s in status if s < r.path.stem}
                ok = ok and set(prior) == earlier and all(
                    status[s] == "rejected" for s in earlier)
        if not ok:
            result.issues.append(schema.error(paths.section, "more than one item per generator"))
    seen: dict[str, str] = {}
    for rec in result.records:
        h = sha256_text(" ".join(rec.text("Question").split()))
        if h in seen and rec.text("Question"):
            result.issues.append(
                schema.error(paths.rel(rec.path), f"same question text as {seen[h]}")
            )
        seen.setdefault(h, paths.rel(rec.path))
    return result


# --------------------------------------------------------------------------
# Diversity (local estimate of the official rubric, from our own labels)


@dataclass
class RuleResult:
    rule: str
    passed: bool
    value: str


def diversity(records: list[Record], cfg: Q2Config) -> tuple[list[RuleResult], dict]:
    n = len(records)
    counts: dict[str, dict[str, int]] = {axis: {} for axis in AXES}
    for r in records:
        for axis in AXES:
            label = (r.meta.get("labels") or {}).get(axis)
            counts[axis][label] = counts[axis].get(label, 0) + 1
    share = lambda axis: max(counts[axis].values(), default=0) / n if n else 0.0  # noqa: E731
    clusters: dict[tuple, list[str]] = {}
    for r in records:
        labels = r.meta.get("labels") or {}
        key = (labels.get("A"), labels.get("B"), r.meta.get("family"))
        clusters.setdefault(key, []).append(str(r.meta.get("submission_id") or r.meta["draft"]))
    dup = [v for v in clusters.values() if len(v) > 1]
    dup_n = sum(len(v) for v in dup)
    c3 = counts["C"].get("C3", 0) / n if n else 0.0
    results = [
        RuleResult("R1", len(counts["A"]) >= cfg.min_a_labels, f"{len(counts['A'])} Axis A labels"),
        RuleResult("R2", share("A") <= cfg.max_a_share, f"top A share {share('A'):.0%}"),
        RuleResult("R3", share("B") <= cfg.max_b_share, f"top B share {share('B'):.0%}"),
        RuleResult(
            "R4",
            share("C") <= cfg.max_c_share and c3 >= cfg.min_c3_share,
            f"top C share {share('C'):.0%}, C3 {c3:.0%}",
        ),
        RuleResult("R5", len(counts["D"]) >= cfg.min_d_labels, f"{len(counts['D'])} Axis D labels"),
        RuleResult(
            "R6",
            (dup_n / n if n else 0) <= cfg.max_dup_share
            and all(len(v) <= cfg.max_cluster for v in dup),
            f"{dup_n}/{n} in near-duplicate clusters, largest {max(map(len, dup), default=0)}",
        ),
    ]
    cells = Counter(tuple(r.meta["labels"].get(axis) for axis in AXES) for r in records)
    return results, {"counts": counts, "clusters": dup, "cells": cells}


def submission_records(paths: RepoPaths, result: Scan) -> list[Record]:
    records = result.accepted()
    if paths.section == "q3":
        from tools.q3 import reviewed_records

        records = records + reviewed_records(paths, records)
    limit = load_config(paths).submission_limit
    if limit is not None and (type(limit) is not int or limit < 1):
        raise ConfigError("submission_limit must be a positive integer")
    return records[:limit]


def diversity_input(paths: RepoPaths, records: list[Record]) -> str:
    """The official diversity prompt with our questions pasted in, numbered."""
    text = (paths.reference_dir / "diversity_prompt.md").read_text(encoding="utf-8")
    match = re.search(r"````\n(.*?)````", text, re.DOTALL)
    if not match:
        raise ValueError("cannot find the prompt block in reference/diversity_prompt.md")
    prompt = match.group(1).replace("<paste your questions here, numbered 1, 2, 3, ...>", "")
    body = "\n\n".join(f"{i}. {r.text('Question')}" for i, r in enumerate(records, 1))
    return prompt.rstrip() + "\n" + body + "\n"


# --------------------------------------------------------------------------
# Actions


TEMPLATE_META: dict[str, Any] = {
    "draft": "",
    "submission_id": None,
    "status": "draft",
    "topic": "",
    "labels": {"A": None, "B": None, "C": None, "D": None},
    "family": "",
    "wellformed": {k: None for k in WELLFORMED_KEYS},
    "verify_script": "",
    "single_shot": {"model": None, "version": None, "date": None, "prompt_sha256": None},
    "grade": {"correct": None, "method": "", "graded_by": None},
    "solved_by": [],
    "accepted_hashes": None,
    "notes": "",
}
TEMPLATE_BODY = "\n\n".join(f"## {s}\n" for s in SECTIONS)

VERIFY_STUB = '''"""Q2 {draft}: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.{draft}")
# TODO: recompute the reference answer by an independent route, e.g.
# c.check("closed-loop poles", abs(value - expected) < 1e-9, f"value={{value}}")
c.finish()
'''


@contextmanager
def allocation_lock(paths):
    """Serialize draft and permanent ID allocation across CLI processes."""
    paths.build_dir.mkdir(parents=True, exist_ok=True)
    lock = paths.build_dir / f".{paths.section}-allocation"
    with lock.open("a+b") as handle:
        handle.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def next_draft(paths: RepoPaths) -> str:
    stems = (p.stem for p in items_dir(paths).glob("d*.md"))
    used = [int(m.group(1)) for s in stems if (m := DRAFT_RE.fullmatch(s))]
    return f"d{max(used, default=0) + 1:03d}"


def new_record(paths: RepoPaths, dry_run: bool = False) -> tuple[Path, Path]:
    if dry_run:
        return _new_record(paths, dry_run=True)
    with allocation_lock(paths):
        return _new_record(paths, dry_run=False)


def _new_record(paths: RepoPaths, dry_run: bool) -> tuple[Path, Path]:
    draft = next_draft(paths)
    meta = dict(TEMPLATE_META, draft=draft, verify_script=f"verify/{paths.section}/{draft}.py",
                reviews={"red_team": "", "blind_second_model": ""})
    path, script = item_file(paths, draft), paths.root / "verify" / paths.section / f"{draft}.py"
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        script.parent.mkdir(parents=True, exist_ok=True)
        write_entry(path, Entry(meta, TEMPLATE_BODY))
        if not script.exists():
            stub = VERIFY_STUB.format(draft=draft).replace("q2", paths.section)
            script.write_text(stub, encoding="utf-8", newline="\n")
    return path, script


class ActionError(RuntimeError):
    pass


def _load(paths: RepoPaths, draft: str) -> Record:
    if not DRAFT_RE.fullmatch(draft):
        raise ActionError("invalid draft id")
    path = item_file(paths, draft)
    entry, issues = read_entry(path, paths.rel(path))
    if entry is None:
        raise ActionError("; ".join(map(str, issues)) or f"{paths.rel(path)} not found")
    sections, sec_issues = record_sections(entry, paths.rel(path))
    if sections is None:
        raise ActionError("; ".join(map(str, sec_issues)))
    return Record(path, entry, sections)


def _set_section(rec: Record, title: str, text: str) -> None:
    parts = []
    for s in SECTIONS:
        content = text if s == title else rec.text(s)
        parts.append(f"## {s}\n\n{content}".rstrip() + "\n")
    rec.entry.body = "\n".join(parts).strip("\n")
    # Line numbers are approximate until the file is re-read; content is exact.
    _, sections = schema.split_sections(rec.entry.body, rec.entry.body_line)
    rec.sections = {s.title: s for s in sections}


def freeze_prompt(paths: RepoPaths, draft: str) -> Path:
    """Mark a draft as sent: write the exact prompt text and record its hash."""
    rec = _load(paths, draft)
    if rec.meta["status"] not in ("draft", "sent"):
        raise ActionError(f"{draft} is {rec.meta['status']}; only drafts can be sent")
    blocking = [
        i for i in check_record(paths, rec) if i.is_error and i.message.startswith("Question")
    ]
    question = rec.text("Question")
    if not question or blocking:
        raise ActionError("fix the Question first: " + "; ".join(map(str, blocking)))
    out = prompt_file(paths, draft)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(question.encode("utf-8"))
    rec.meta["single_shot"]["prompt_sha256"] = sha256_text(question)
    rec.meta["status"] = "sent"
    write_entry(rec.path, rec.entry)
    return out


def record_response(
    paths: RepoPaths, draft: str, response: Path, model: str, version: str, date: str
) -> None:
    rec = _load(paths, draft)
    if rec.meta["status"] != "sent":
        raise ActionError(f"{draft} is {rec.meta['status']}; record a response only after `send`")
    if rec.meta["single_shot"].get("prompt_sha256") != sha256_text(rec.text("Question")):
        raise ActionError("Question changed after it was sent; send it again")
    raw = response.read_text(encoding="utf-8")
    if not raw.strip():
        raise ActionError("response file is empty")
    store_response(paths, rec, raw, model, version, date)


def store_response(paths, rec, raw, model, version, date, *, rejection=None, effort=None):
    if rec.meta["single_shot"].get("prompt_sha256") != sha256_text(rec.text("Question")):
        raise ActionError("frozen prompt changed")
    dest = raw_file(paths, rec.path.stem)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8"))
    rec.meta["solved_by"] = [*(rec.meta.get("solved_by") or []),
                             {"model": model, "version": version, "effort": effort, "tools": []}]
    rec.meta["single_shot"].update(model=model, version=version, date=date)
    rec.meta["status"] = "rejected" if rejection else "answered"
    if rejection:
        rec.meta["notes"] = (rec.meta["notes"] + "\n" + rejection).strip()
    _set_section(rec, "Model Answer", normalize_answer(raw))
    write_entry(rec.path, rec.entry)


def accept(paths: RepoPaths, draft: str, auto_grade: bool = False) -> str:
    with allocation_lock(paths):
        return _accept(paths, draft, auto_grade)


def _accept(paths: RepoPaths, draft: str, auto_grade: bool) -> str:
    rec = _load(paths, draft)
    if rec.meta["status"] != "answered":
        raise ActionError(f"{draft} is {rec.meta['status']}; only answered records can be accepted")
    current = scan(paths)
    blocking = [i for i in current.errors if i.path == paths.rel(rec.path)
                or i.path in (paths.section, f"{paths.section}/items")]
    if blocking:
        raise ActionError("; ".join(i.message for i in blocking))
    if not all((rec.meta.get("reviews") or {}).get(key)
               for key in ("red_team", "blind_second_model")):
        raise ActionError("well-formedness needs a recorded red-team review and blind solve")
    if auto_grade:
        from tools import gen
        gen.grade(paths, rec)
    if paths.section == "q3":
        script = rec.meta["verify_script"]
        if not script or not (paths.root / script).is_file():
            raise ActionError("Q3 needs an existing reference verifier")
        if not evidence.run_scripts(paths, [script])[0].passed:
            raise ActionError("Q3 reference verification failed")
    sid = f"{paths.section.upper()}-{len(current.accepted()) + 1:03d}"
    rec.meta["submission_id"] = sid
    rec.meta["status"] = "accepted"
    rec.meta["accepted_hashes"] = accepted_hashes(paths, rec)
    problems = [i for i in check_record(paths, rec) if i.is_error]
    if problems:
        raise ActionError("cannot accept: " + "; ".join(i.message for i in problems))
    write_entry(rec.path, rec.entry)
    return sid


def withdraw(paths: RepoPaths, drafts: list[str], reason: str) -> dict[str, str]:
    """Withdraw accepted items from the submission and renumber the rest without gaps.

    The record keeps its reply, grade and evidence; it only leaves the submitted set.
    Returns {draft: new submission_id} for every accepted record whose ID changed.
    """
    if not reason.strip():
        raise ActionError("a withdrawal needs a reason")
    with allocation_lock(paths):
        current = scan(paths)
        if current.errors:
            raise ActionError("fix validation errors before withdrawing: "
                              + "; ".join(i.message for i in current.errors[:5]))
        accepted = current.accepted()
        by_draft = {r.meta["draft"]: r for r in accepted}
        missing = [d for d in drafts if d not in by_draft]
        if missing:
            raise ActionError(f"not accepted, cannot withdraw: {missing}")
        out = set(drafts)
        changed: dict[str, str] = {}
        pending = []
        for rec in accepted:
            draft = rec.meta["draft"]
            if draft in out:
                old = rec.meta["submission_id"]
                rec.meta["status"] = "withdrawn"
                rec.meta["submission_id"] = None
                note = f"Withdrawn from submission (was {old}): {reason.strip()}"
                rec.meta["notes"] = f"{rec.meta.get('notes') or ''} {note}".strip()
                changed[draft] = "withdrawn"
            else:
                pending.append(rec)
        for i, rec in enumerate(pending, 1):
            sid = f"{paths.section.upper()}-{i:03d}"
            if rec.meta["submission_id"] != sid:
                changed[rec.meta["draft"]] = sid
                rec.meta["submission_id"] = sid
        for rec in accepted:
            if rec.meta["draft"] in changed:
                write_entry(rec.path, rec.entry)
        return changed


# --------------------------------------------------------------------------
# Build


def render_section(records: list[Record], section: str = "q2") -> str:
    label, source = (("Correct Answer", "Reference Answer") if section == "q3"
                     else ("Model answer", "Model Answer"))
    blocks = []
    for r in records:
        blocks.append(
            f"### {r.meta['submission_id']}\n\n"
            f"**Question:**\n{r.text('Question')}\n\n"
            f"**{label}:**\n{r.text(source)}\n\n"
            f"**Topic:**\n{r.meta['topic']}\n"
        )
    return "\n".join(blocks)


def q2_section_file(paths: RepoPaths) -> Path:
    return paths.build_dir / f"{paths.section}_section.md"


def next_cell(records, cfg):
    _, details = diversity(records, cfg)
    counts = details["counts"]
    n = len(records) + 1

    def rank(cell):
        projected = [counts[axis].get(label, 0) + 1 for axis, label in zip(AXES, cell, strict=True)]
        caps = [cfg.max_a_share, cfg.max_b_share, cfg.max_c_share]
        excess = sum(max(0, projected[i] / n - cap) for i, cap in enumerate(caps))
        needs_c3 = counts["C"].get("C3", 0) / n < cfg.min_c3_share
        return (details["cells"][cell], excess, needs_c3 and cell[2] != "C3", sum(projected))

    return min(product(*AXES.values()), key=rank)
