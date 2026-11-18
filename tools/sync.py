"""Deterministic review packets, progress and model disclosures."""

import json
from collections import Counter

from tools import schema

BEGIN = "<!-- BEGIN GENERATED Q1 PROGRESS -->"
END = "<!-- END GENERATED Q1 PROGRESS -->"


def render_packet(scan, cfg, paths):
    lines = ["# Independent review packet", "", "Problem statements only; no proposed answers.", ""]
    for key in cfg.slots():
        answer, problem = scan.answers.get(key), scan.problems.get(key)
        if not answer or not problem:
            continue
        status, confidence = answer.meta.get("status"), answer.meta.get("confidence")
        low = (
            isinstance(confidence, (int, float))
            and not isinstance(confidence, bool)
            and confidence < 0.97
        )
        if status != "flagged" and not (
            status == "verified" and (low or problem.meta.get("has_figure"))
        ):
            continue
        lines += [
            f"## {schema.answer_id(*key)}",
            "",
            f"Source: {paths.rel(paths.problem_file(*key))}; "
            f"page {problem.meta.get('source_page')}",
            "",
            f"Figure notes: {problem.meta.get('figure_notes', '')}".rstrip(),
            "",
            problem.body,
            "",
        ]
    return "\n".join(lines).rstrip() + "\n"


def render_progress(scan, cfg, existing=""):
    lines = [
        BEGIN,
        "",
        "| Tier | Verified | Drafted | Flagged | Unsolved | Omitted |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    total = Counter()
    for tier in cfg.tiers:
        counts = Counter(e.meta.get("status") for (t, _), e in scan.answers.items() if t == tier)
        total.update(counts)
        lines.append(
            f"| {tier} | "
            + " | ".join(
                str(counts[s]) for s in ("verified", "drafted", "flagged", "unsolved", "omitted")
            )
            + " |"
        )
    transcriptions = Counter(e.meta.get("transcription_status") for e in scan.problems.values())
    lines += [
        "",
        f"Declared verified: {total['verified']}/{cfg.total_problems}; threshold: {cfg.threshold}.",
        f"Double-checked transcriptions: {transcriptions['double_checked']}/{cfg.total_problems}.",
        f"Validation: {len(scan.errors)} errors, {len(scan.warnings)} warnings.",
        "",
        END,
    ]
    block = "\n".join(lines)
    if BEGIN in existing and END in existing:
        start, stop = existing.index(BEGIN), existing.index(END) + len(END)
        return existing[:start] + block + existing[stop:]
    return block + "\n\n" + existing


def render_disclosures(scan, cfg):
    records = set()
    for entry in scan.answers.values():
        sections, _ = schema.answer_sections(entry, "answer")
        if (
            entry.meta.get("status") not in cfg.build_include_statuses
            or not sections
            or not sections["Final Answer"].text
        ):
            continue
        for record in entry.meta.get("solved_by", []):
            records.add(json.dumps(record, sort_keys=True, ensure_ascii=False))
    lines = [
        "# Model disclosures",
        "",
        "Recorded provenance for included answers; null means not recorded.",
        "",
    ]
    lines += [f"- `{record}`" for record in sorted(records)]
    return "\n".join(lines) + "\n"
