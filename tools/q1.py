"""Question 1 operations on the repository: init, status, validate, build.

The entry formats and single-file checks live in :mod:`tools.schema`; this
module handles config, file I/O and the tree as a whole. Nothing here ever sets
an answer's status: tools create blank records and read them, nothing more.
"""

from __future__ import annotations

import copy
from collections import Counter
from collections.abc import Iterator, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml
from rich import box
from rich.console import Console
from rich.table import Table
from rich.text import Text

from tools import evidence, schema
from tools.paths import TIERS, RepoPaths, entry_filename
from tools.schema import Entry, Issue

# --------------------------------------------------------------------------
# Config

CONFIG_KEYS = (
    "build_include_statuses",
    "short_answer_warning_chars",
    "rasterize_dpi",
    "threshold",
    "total_problems",
    "tiers",
    "reference_hashes",
)
MIN_DPI, MAX_DPI = 36, 1200


class ConfigError(ValueError):
    """config/q1.yaml is missing or invalid."""


@dataclass(frozen=True)
class Q1Config:
    build_include_statuses: tuple[str, ...]
    short_answer_warning_chars: int
    rasterize_dpi: int
    threshold: int
    total_problems: int
    tiers: dict[str, int]
    reference_hashes: dict[str, str] = field(default_factory=dict)

    def slots(self) -> Iterator[tuple[str, int]]:
        """Every (tier, number) in submission order: easy 1.., medium 1.., hard 1.."""
        for tier in TIERS:
            for number in range(1, self.tiers[tier] + 1):
                yield tier, number


def load_config(paths: RepoPaths) -> Q1Config:
    where = paths.rel(paths.config_file)
    try:
        raw = yaml.safe_load(paths.config_file.read_bytes().decode("utf-8"))
    except FileNotFoundError:
        raise ConfigError(f"{where}: file not found") from None
    except (UnicodeDecodeError, yaml.YAMLError) as exc:
        raise ConfigError(f"{where}: cannot be read: {' '.join(str(exc).split())}") from None
    return parse_config(raw, where)


def parse_config(raw: Any, where: str = "config") -> Q1Config:
    if not isinstance(raw, dict):
        raise ConfigError(f"{where}: must be a YAML mapping")
    problems: list[str] = []
    missing = [k for k in CONFIG_KEYS if k not in raw]
    unknown = [str(k) for k in raw if k not in CONFIG_KEYS]
    if missing:
        problems.append(f"missing keys: {', '.join(missing)}")
    if unknown:
        problems.append(f"unknown keys: {', '.join(unknown)}")

    def integer(key: str, low: int, high: int | None = None) -> int:
        value = raw.get(key)
        if key in raw and not (
            schema.is_int(value) and value >= low and (high is None or value <= high)
        ):
            limit = f"{low}-{high}" if high is not None else f">= {low}"
            problems.append(f"`{key}` must be an integer {limit} (got {schema.show(value)})")
        return value if schema.is_int(value) else 0

    statuses = raw.get("build_include_statuses")
    if "build_include_statuses" in raw:
        if not (isinstance(statuses, list) and all(isinstance(s, str) for s in statuses)):
            problems.append("`build_include_statuses` must be a list of statuses")
            statuses = []
        else:
            bad = [s for s in statuses if s not in schema.ANSWER_STATUSES]
            never = [s for s in statuses if s in schema.NEVER_BUILT_STATUSES]
            if bad:
                problems.append(
                    f"`build_include_statuses` has unknown statuses {bad} "
                    f"(allowed: {', '.join(schema.ANSWER_STATUSES)})"
                )
            if never:
                problems.append(
                    f"`build_include_statuses` must never include {never}: "
                    "unsolved and omitted answers are never built"
                )
    short = integer("short_answer_warning_chars", 0)
    dpi = integer("rasterize_dpi", MIN_DPI, MAX_DPI)
    threshold = integer("threshold", 1)
    total = integer("total_problems", 1)

    tiers = raw.get("tiers")
    tier_counts: dict[str, int] = {}
    if "tiers" in raw:
        if not isinstance(tiers, dict) or list(tiers) != list(TIERS):
            problems.append(
                f"`tiers` must map exactly {', '.join(TIERS)} (in that order) to counts"
            )
        elif not all(schema.is_int(v) and 1 <= v <= 99 for v in tiers.values()):
            problems.append("`tiers` counts must be integers from 1 to 99")
        else:
            tier_counts = dict(tiers)
            if total and sum(tier_counts.values()) != total:
                problems.append(
                    f"`tiers` add up to {sum(tier_counts.values())}, "
                    f"but `total_problems` is {total}"
                )
    if threshold and total and threshold > total:
        problems.append(f"`threshold` ({threshold}) is larger than `total_problems` ({total})")

    reference_hashes = raw.get("reference_hashes", {})
    if (
        not isinstance(reference_hashes, dict)
        or not reference_hashes
        or any(
            not isinstance(k, str)
            or not k.startswith("reference/")
            or ".." in Path(k).parts
            or not isinstance(v, str)
            or len(v) != 64
            or any(c not in "0123456789abcdef" for c in v)
            for k, v in reference_hashes.items()
        )
    ):
        problems.append("`reference_hashes` must map reference/ paths to SHA-256 digests")
    if problems:
        raise ConfigError(f"{where}:\n  - " + "\n  - ".join(problems))
    return Q1Config(
        build_include_statuses=tuple(statuses),
        short_answer_warning_chars=short,
        rasterize_dpi=dpi,
        threshold=threshold,
        total_problems=total,
        tiers=tier_counts,
        reference_hashes=reference_hashes,
    )


# --------------------------------------------------------------------------
# Reading and writing entries


def read_entry(path: Path, rel: str) -> tuple[Entry | None, list[Issue]]:
    """Read one entry file. Returns (entry or None, issues).

    Files are read as bytes and decoded as UTF-8, so nothing (LaTeX
    backslashes included) is altered on the way in. A BOM or CRLF line endings
    give a warning and are normalized in memory.
    """
    issues: list[Issue] = []
    try:
        data = path.read_bytes()
    except OSError as exc:
        return None, [schema.error(rel, f"cannot read file: {exc}")]
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        return None, [schema.error(rel, f"not valid UTF-8 (byte {exc.start}); save it as UTF-8")]
    if text.startswith("﻿"):
        text = text[1:]
        issues.append(
            schema.warning(rel, "file starts with a byte-order mark; save as UTF-8 without BOM")
        )
    if "\r" in text:
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        issues.append(
            schema.warning(
                rel, "file has CRLF line endings; the repo uses LF (normalized when read)"
            )
        )
    try:
        return schema.parse_entry(text), issues
    except schema.EntryParseError as exc:
        return None, [*issues, schema.error(rel, str(exc))]


def write_entry(path: Path, entry: Entry) -> None:
    """Write an entry in canonical form: UTF-8, LF line endings."""
    path.write_bytes(schema.serialize_entry(entry.meta, entry.body).encode("utf-8"))


# --------------------------------------------------------------------------
# Tree scan (shared by validate, status and build)


@dataclass
class TreeScan:
    problems: dict[tuple[str, int], Entry] = field(default_factory=dict)
    answers: dict[tuple[str, int], Entry] = field(default_factory=dict)
    issues: list[Issue] = field(default_factory=list)

    @property
    def errors(self) -> list[Issue]:
        return [i for i in self.issues if i.is_error]

    @property
    def warnings(self) -> list[Issue]:
        return [i for i in self.issues if not i.is_error]


def _number_ranges(numbers: list[int]) -> str:
    """[1, 2, 3, 7] -> "01-03.md, 07.md"."""
    parts: list[str] = []
    start = prev = numbers[0]
    for n in [*numbers[1:], None]:
        if n is not None and n == prev + 1:
            prev = n
            continue
        parts.append(f"{start:02d}.md" if start == prev else f"{start:02d}-{prev:02d}.md")
        if n is not None:
            start = prev = n
    return ", ".join(parts)


def scan_tree(paths: RepoPaths, cfg: Q1Config) -> TreeScan:
    """Load every problem and answer file and check it. Never writes anything."""
    scan = TreeScan()
    kinds = (
        ("problem", paths.problems_dir, scan.problems, {"_TEMPLATE.md", "_pages"}),
        ("answer", paths.answers_dir, scan.answers, {"_TEMPLATE.md"}),
    )
    for kind, base, store, allowed_extra in kinds:
        rel_base = paths.rel(base)
        if not base.is_dir():
            scan.issues.append(schema.error(f"{rel_base}/", "folder is missing"))
            continue
        allowed = set(TIERS) | allowed_extra
        for child in sorted(base.iterdir()):
            if child.name.startswith(".") or child.name in allowed:
                continue
            what = "folder" if child.is_dir() else "file"
            belong = ", ".join(sorted(allowed))
            scan.issues.append(
                schema.error(
                    paths.rel(child),
                    f"unexpected {what} in {rel_base}/ (only {belong} belong there)",
                )
            )
        for tier in TIERS:
            count = cfg.tiers[tier]
            tier_dir = base / tier
            rel_dir = paths.rel(tier_dir)
            expected = {entry_filename(n): n for n in range(1, count + 1)}
            if not tier_dir.is_dir():
                scan.issues.append(
                    schema.error(f"{rel_dir}/", f"folder is missing (expected {count} files)")
                )
                continue
            present: list[str] = []
            for child in sorted(tier_dir.iterdir()):
                if child.name.startswith("."):
                    continue
                if child.name in expected and child.is_file():
                    present.append(child.name)
                else:
                    scan.issues.append(
                        schema.error(
                            paths.rel(child),
                            f"extra file: tier {tier} has {count} problems, so only "
                            f"{_number_ranges(list(range(1, count + 1)))} belong in {rel_dir}/",
                        )
                    )
            missing = [n for name, n in expected.items() if name not in present]
            if missing:
                scan.issues.append(
                    schema.error(
                        f"{rel_dir}/",
                        f"missing {len(missing)} {kind} file(s): {_number_ranges(missing)}",
                    )
                )
            for name in present:
                number = expected[name]
                path = tier_dir / name
                rel = paths.rel(path)
                entry, issues = read_entry(path, rel)
                scan.issues += issues
                if entry is None:
                    continue
                store[(tier, number)] = entry
                if kind == "problem":
                    scan.issues += schema.check_problem(entry, rel, cfg.tiers, (tier, number))
                else:
                    scan.issues += schema.check_answer(
                        entry, rel, cfg.tiers, cfg.short_answer_warning_chars, (tier, number)
                    )
                    script = entry.meta.get("verify_script")
                    if isinstance(script, str) and script.strip():
                        if not (paths.root / script).is_file():
                            scan.issues.append(
                                schema.error(rel, f"`verify_script` {script!r} does not exist")
                            )
    scan.issues += evidence.audit(paths, scan.problems, scan.answers, cfg.reference_hashes)
    scan.issues.sort(key=lambda i: (i.path, i.line or 0))
    return scan


# --------------------------------------------------------------------------
# init


class TemplateError(ValueError):
    """A _TEMPLATE.md file cannot be used to create entries."""


@dataclass
class InitResult:
    created: list[Path] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)


def _load_template(paths: RepoPaths, path: Path, kind: str, cfg: Q1Config) -> Entry:
    rel = paths.rel(path)
    entry, issues = read_entry(path, rel)
    if entry is None:
        raise TemplateError("; ".join(str(i) for i in issues) or f"{rel}: cannot be read")
    if kind == "problem":
        issues += schema.check_problem(entry, rel, cfg.tiers)
        blank = schema.BLANK_PROBLEM_FIELDS
    else:
        issues += schema.check_answer(entry, rel, cfg.tiers, cfg.short_answer_warning_chars)
        blank = schema.BLANK_ANSWER_FIELDS
    errors = [i for i in issues if i.is_error]
    if errors:
        raise TemplateError("template is invalid:\n  " + "\n  ".join(str(e) for e in errors))
    for key, value in blank.items():
        if entry.meta.get(key) != value:
            raise TemplateError(
                f"{rel}: `{key}` is {schema.show(entry.meta.get(key))}, but templates must be "
                f"blank ({schema.show(value)}); init never pre-fills data"
            )
    if kind == "problem":
        if entry.body.strip():
            raise TemplateError(f"{rel}: the problem template body must be empty")
    else:
        sections, _ = schema.answer_sections(entry, rel)
        if sections is None or any(s.text for s in sections.values()):
            raise TemplateError(
                f"{rel}: the answer template body must be the three empty section headings"
            )
    return entry


def init_entries(paths: RepoPaths, cfg: Q1Config, dry_run: bool = False) -> dict[str, InitResult]:
    """Create every missing problem and answer file from the templates.

    Existing files are never opened for writing: files are created with
    exclusive-create mode, so even a race cannot overwrite one. Returns
    {"problems": ..., "answers": ...} with created and skipped paths.
    """
    templates = {
        "problems": _load_template(paths, paths.problem_template, "problem", cfg),
        "answers": _load_template(paths, paths.answer_template, "answer", cfg),
    }
    results = {"problems": InitResult(), "answers": InitResult()}
    for tier, number in cfg.slots():
        targets = (
            ("problems", paths.problem_file(tier, number)),
            ("answers", paths.answer_file(tier, number)),
        )
        for kind, path in targets:
            if path.exists():
                results[kind].skipped.append(path)
                continue
            if not dry_run:
                template = templates[kind]
                meta = copy.deepcopy(template.meta)
                meta["tier"] = tier
                meta["number"] = number
                if kind == "answers":
                    meta["id"] = schema.answer_id(tier, number)
                text = schema.serialize_entry(meta, template.body)
                path.parent.mkdir(parents=True, exist_ok=True)
                try:
                    with path.open("xb") as handle:
                        handle.write(text.encode("utf-8"))
                except FileExistsError:
                    results[kind].skipped.append(path)
                    continue
            results[kind].created.append(path)
    return results


# --------------------------------------------------------------------------
# build


class BuildError(RuntimeError):
    """The Q1 section cannot be built."""


Q1_HEADING = "## Question 1"


def q1_section_bounds(lines: list[str]) -> tuple[int, int]:
    """Line indexes of `## Question 1` and of the next `## ` heading (or the end).

    Shared with the future full-submission builder, which will replace this
    range of the template with the rendered section.
    """
    start = next((i for i, line in enumerate(lines) if line.rstrip() == Q1_HEADING), None)
    if start is None:
        raise BuildError(f"submission template has no `{Q1_HEADING}` heading")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return start, end


def template_q1_instructions(template_text: str) -> str:
    """The instruction paragraph under `## Question 1`, exactly as in the template."""
    lines = template_text.replace("\r\n", "\n").split("\n")
    start, end = q1_section_bounds(lines)
    section = lines[start + 1 : end]
    stop = next((i for i, line in enumerate(section) if line.startswith("### ")), len(section))
    text, _ = schema.trim_blank_lines(section[:stop], 0)
    if not text:
        raise BuildError(f"submission template has no instructions under `{Q1_HEADING}`")
    return text


@dataclass(frozen=True)
class RenderedSection:
    text: str
    included: tuple[str, ...]  # answer ids, in output order
    skipped_empty: tuple[str, ...]  # included status but empty Final Answer


def render_q1_section(
    template_text: str, answers: Mapping[tuple[str, int], Entry], cfg: Q1Config
) -> RenderedSection:
    """Render the Q1 section of the submission. Pure: no I/O.

    Output: the template's `## Question 1` heading and instruction paragraph,
    then one `### 1.N.<tier>` / `**Answer:**` block per included answer, in
    order easy, medium, hard. The template's placeholder `### 1.N` headings are
    replaced, not kept.
    """
    include = set(cfg.build_include_statuses) - schema.NEVER_BUILT_STATUSES
    parts = [Q1_HEADING, "", template_q1_instructions(template_text)]
    included: list[str] = []
    skipped: list[str] = []
    for tier, number in cfg.slots():
        entry = answers.get((tier, number))
        if entry is None or entry.meta.get("status") not in include:
            continue
        aid = schema.answer_id(tier, number)
        final = schema.final_answer(entry)
        if not final:
            skipped.append(aid)
            continue
        parts += ["", f"### {aid}", "", "**Answer:**", final]
        included.append(aid)
    return RenderedSection("\n".join(parts) + "\n", tuple(included), tuple(skipped))


@dataclass(frozen=True)
class BuildResult:
    section: RenderedSection
    output: Path
    written: bool


def build_q1(paths: RepoPaths, cfg: Q1Config, dry_run: bool = False) -> BuildResult:
    """Validate, then write build/q1_section.md (UTF-8, LF)."""
    scan = scan_tree(paths, cfg)
    if scan.errors:
        raise BuildError(
            f"validation found {len(scan.errors)} error(s); run `python -m tools validate` "
            "and fix them before building"
        )
    try:
        template = paths.submission_template.read_bytes().decode("utf-8")
    except FileNotFoundError:
        raise BuildError(f"{paths.rel(paths.submission_template)} not found") from None
    section = render_q1_section(template, scan.answers, cfg)
    if not dry_run:
        paths.build_dir.mkdir(parents=True, exist_ok=True)
        paths.q1_section_file.write_bytes(section.text.encode("utf-8"))
    return BuildResult(section, paths.q1_section_file, written=not dry_run)


# --------------------------------------------------------------------------
# status


@dataclass
class StatusReport:
    tiers: dict[str, int]
    threshold: int
    answers: dict[str, Counter[str]]  # tier -> status counts (+ "missing", "invalid")
    transcription: dict[str, Counter[str]]  # tier -> status counts (+ "missing", "invalid")
    has_figure: Counter[str]
    computational: Counter[str]
    flagged: list[tuple[str, str]]  # (id, notes)
    errors: int
    warnings: int

    def total(self, counts: dict[str, Counter[str]], key: str) -> int:
        return sum(c[key] for c in counts.values())


def status_report(paths: RepoPaths, cfg: Q1Config) -> StatusReport:
    scan = scan_tree(paths, cfg)
    report = StatusReport(
        tiers=dict(cfg.tiers),
        threshold=cfg.threshold,
        answers={t: Counter() for t in TIERS},
        transcription={t: Counter() for t in TIERS},
        has_figure=Counter(),
        computational=Counter(),
        flagged=[],
        errors=len(scan.errors),
        warnings=len(scan.warnings),
    )
    for tier, number in cfg.slots():
        answer = scan.answers.get((tier, number))
        if answer is None:
            report.answers[tier]["missing"] += 1
        else:
            status = answer.meta.get("status")
            report.answers[tier][status if status in schema.ANSWER_STATUSES else "invalid"] += 1
            if status == "flagged":
                notes = answer.meta.get("notes")
                report.flagged.append(
                    (schema.answer_id(tier, number), notes if isinstance(notes, str) else "")
                )
        problem = scan.problems.get((tier, number))
        if problem is None:
            report.transcription[tier]["missing"] += 1
        else:
            status = problem.meta.get("transcription_status")
            valid = status in schema.TRANSCRIPTION_STATUSES
            report.transcription[tier][status if valid else "invalid"] += 1
            report.has_figure[tier] += problem.meta.get("has_figure") is True
            report.computational[tier] += problem.meta.get("computational") is True
    return report


def render_status(report: StatusReport, console: Console) -> None:
    total_problems = sum(report.tiers.values())
    extra = [k for k in ("missing", "invalid") if report.total(report.answers, k)]

    answers = Table(title="Q1 answers by status", box=box.SIMPLE_HEAVY, title_justify="left")
    answers.add_column("Tier")
    answers.add_column("Problems", justify="right")
    for name in (*schema.ANSWER_STATUSES, *extra):
        answers.add_column(name, justify="right")
    for tier in TIERS:
        counts = report.answers[tier]
        answers.add_row(
            tier,
            str(report.tiers[tier]),
            *(str(counts[s]) for s in (*schema.ANSWER_STATUSES, *extra)),
        )
    answers.add_section()
    answers.add_row(
        "total",
        str(total_problems),
        *(str(report.total(report.answers, s)) for s in (*schema.ANSWER_STATUSES, *extra)),
    )
    console.print(answers)

    verified = report.total(report.answers, "verified")
    console.print(
        f"Verified: {verified} / {report.threshold} threshold "
        f"({100 * verified / report.threshold:.0f}%)   "
        f"{verified} / {total_problems} problems ({100 * verified / total_problems:.0f}%)",
        markup=False,
    )
    console.print()

    t_extra = [k for k in ("missing", "invalid") if report.total(report.transcription, k)]
    t_columns = (*schema.TRANSCRIPTION_STATUSES, *t_extra)
    transcription = Table(title="Problem transcription", box=box.SIMPLE_HEAVY, title_justify="left")
    transcription.add_column("Tier")
    transcription.add_column("Problems", justify="right")
    for name in (*t_columns, "has_figure", "computational"):
        transcription.add_column(name, justify="right")
    for tier in TIERS:
        counts = report.transcription[tier]
        transcription.add_row(
            tier,
            str(report.tiers[tier]),
            *(str(counts[s]) for s in t_columns),
            str(report.has_figure[tier]),
            str(report.computational[tier]),
        )
    transcription.add_section()
    transcription.add_row(
        "total",
        str(total_problems),
        *(str(report.total(report.transcription, s)) for s in t_columns),
        str(sum(report.has_figure.values())),
        str(sum(report.computational.values())),
    )
    console.print(transcription)

    if report.flagged:
        flagged = Table(
            title=f"Flagged answers ({len(report.flagged)})",
            box=box.SIMPLE_HEAVY,
            title_justify="left",
        )
        flagged.add_column("id")
        flagged.add_column("notes")
        for aid, notes in report.flagged:
            flagged.add_row(aid, Text(notes))
        console.print(flagged)
    else:
        console.print("Flagged answers: none", markup=False)

    console.print(
        f"Validation: {report.errors} error(s), {report.warnings} warning(s)"
        + (
            "  (run `python -m tools validate` for details)"
            if report.errors or report.warnings
            else ""
        ),
        markup=False,
    )
