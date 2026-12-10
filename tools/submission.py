"""Assemble the official Markdown and check its fields against source records."""

import json
import re

import yaml

from tools import q1, q2, schema, sync
from tools.paths import RepoPaths


def _pair(record):
    return record["model"], record.get("version") or "unrecorded"


def answering_models(paths, scan, cfg):
    """(model, version) pairs that produced the answers, listed first in the header.

    Q1: the first solved_by entry of each included answer (its original solver).
    Q2: the single-shot model of each pair. Q3: the baseline stand-in that answered each
    question (single_shot for proxy records, the Sonnet 5 screen entries for bank entries).
    """
    first = {1: set(), 2: set(), 3: set()}
    for entry in scan.answers.values():
        sections, _ = schema.answer_sections(entry, "answer")
        if (entry.meta.get("status") in cfg.build_include_statuses and sections
                and sections["Final Answer"].text and entry.meta.get("solved_by")):
            first[1].add(_pair(entry.meta["solved_by"][0]))
    for n in (2, 3):
        scoped = RepoPaths(paths.root, f"q{n}")
        for rec in q2.submission_records(scoped, q2.scan(scoped)):
            if shot := rec.meta.get("single_shot"):
                first[n].add(_pair(shot))
            elif n == 3:
                first[n].update(_pair(r) for r in rec.meta["solved_by"]
                                if r["model"].startswith("Claude Sonnet 5 ("))
    return first


def disclosures(paths, scan, cfg):
    text = sync.render_disclosures(scan, cfg)
    groups = {}
    primary = answering_models(paths, scan, cfg)
    q1_models = [json.loads(line[3:-1]) for line in text.splitlines() if line.startswith("- ")]
    for n in (1, 2, 3):
        records = q1_models
        if n != 1:
            records = []
            scoped = RepoPaths(paths.root, f"q{n}")
            for rec in q2.submission_records(scoped, q2.scan(scoped)):
                records.extend(rec.meta["solved_by"])
                if shot := rec.meta.get("single_shot"):
                    records.append({"model": shot["model"], "version": shot["version"]})
            # Models that reviewed the whole submitted set (audits, diversity prompt) rather
            # than one record; listed in config/q<n>.yaml under set_reviewers.
            cfg_path = paths.root / "config" / f"q{n}.yaml"
            if cfg_path.exists():
                raw = yaml.safe_load(cfg_path.read_text("utf-8")) or {}
                records.extend(raw.get("set_reviewers") or [])
            if records:
                text += f"\n## Question {n}\n\n"
                text += "".join(
                    f"- {record}\n"
                    for record in sorted(
                        {json.dumps(r, sort_keys=True, ensure_ascii=False) for r in records}
                    )
                )
        # Answering models first, then reviewers, auditors and other contributors.
        pairs = sorted({_pair(r) for r in records}, key=lambda p: (p not in primary[n], p))
        groups[f"question_{n}"] = {
            "name": ", ".join(m for m, _ in pairs),
            "version": ", ".join(v for _, v in pairs),
        }
    model_yaml = yaml.safe_dump({"models": groups}, sort_keys=False)
    return f"{text}\n```yaml\n{model_yaml}```\n"



def read_fields(body, section):
    labels = {
        1: ["Answer"],
        2: ["Question", "Model answer", "Topic"],
        3: ["Question", "Correct Answer", "Topic"],
    }[section]
    entries = []
    parts = re.split(r"^### (.+)$", body, flags=re.M)
    for heading, block in zip(parts[1::2], parts[2::2], strict=True):
        fields = re.split(
            r"^\*\*(Answer|Model answer|Question|Topic|Correct Answer):\*\*$", block, flags=re.M
        )
        if fields[0].strip() or fields[1::2] != labels:
            raise ValueError(f"invalid field layout for {heading}")
        entries.append((heading, *(value.strip() for value in fields[2::2])))
    return entries


def build(paths, cfg):
    template = paths.submission_template.read_text("utf-8")
    first = q1.build_q1(paths, cfg)
    scan = q1.scan_tree(paths, cfg)
    disclosure = disclosures(paths, scan, cfg)
    (paths.build_dir / "model_disclosures.md").write_text(disclosure, "utf-8", newline="\n")
    fence = re.compile(r"^```yaml\n(.*?)^```$", re.M | re.S)
    header = yaml.safe_load(fence.search(template)[1])
    header.update(yaml.safe_load(fence.search(disclosure)[1]))
    # Only the template's YAML block goes in the submission (user decision 2026-12-09); the
    # detailed provenance stays in build/model_disclosures.md.
    header_yaml = yaml.safe_dump(header, sort_keys=False, allow_unicode=True)
    document = fence.sub(lambda _: f"```yaml\n{header_yaml}```", template, count=1)
    expected = {}
    for n in (1, 2, 3):
        heading = f"## Question {n}\n"
        start = document.index(heading)
        end = document.index("\n## ", start + len(heading))
        if n == 1:
            body = first.output.read_text("utf-8").rstrip()
            expected[n] = [
                (aid, q1.schema.final_answer(scan.answers[tier, number]))
                for tier, number in cfg.slots()
                if (aid := q1.schema.answer_id(tier, number)) in first.section.included
            ]
        else:
            scoped = RepoPaths(paths.root, f"q{n}")
            result = q2.scan(scoped)
            if result.errors:
                raise ValueError("; ".join(i.message for i in result.errors))
            records = q2.submission_records(scoped, result)
            section = q2.render_section(records, scoped.section)
            q2.q2_section_file(scoped).write_text(section, "utf-8", newline="\n")
            body = document[start:end].split("\n### ", 1)[0].rstrip() + "\n\n" + section.rstrip()
            expected[n] = [
                (
                    r.meta["submission_id"],
                    r.text("Question"),
                    r.text("Reference Answer" if n == 3 else "Model Answer"),
                    r.meta["topic"],
                )
                for r in records
            ]
        document = document[:start] + body.rstrip() + "\n" + document[end:]
    for n, entries in expected.items():
        body = document.split(f"\n## Question {n}\n", 1)[1].split("\n## ", 1)[0]
        if read_fields(body, n) != entries:
            raise ValueError(f"Question {n} failed submission round-trip")
    if yaml.safe_load(fence.search(document)[1]) != header:
        raise ValueError("model header failed round-trip")
    dest = paths.build_dir / "submission_template.md"
    dest.write_text(document, encoding="utf-8", newline="\n")
    return dest
