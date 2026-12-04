"""Read-only loaders: accepted Q2 records, the riddle bank, and the diversity bank."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from harness.config import REPO_ROOT

RIDDLE_FIELDS = ("id", "name", "riddle_text", "trick", "trick_answer", "fools_answer",
                 "defusal", "defused_example", "control_analogue")


@dataclass(frozen=True)
class Q2Item:
    draft: str
    topic: str
    labels: dict
    family: str
    question: str
    answer: str
    path: str


@dataclass(frozen=True)
class Riddle:
    id: str
    name: str
    riddle_text: str
    trick: str
    trick_answer: str
    fools_answer: str
    defusal: str
    defused_example: str
    control_analogue: str
    placeholder: bool = False


def split_record(text: str) -> tuple[dict, dict[str, str]]:
    """Split a markdown record into (front matter, {section heading: body})."""
    meta: dict = {}
    body = text
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        meta = yaml.safe_load(fm) or {}
    sections: dict[str, str] = {}
    current = None
    for line in body.splitlines():
        m = re.match(r"^## (.+?)\s*$", line)
        if m:
            current = m.group(1)
            sections[current] = ""
        elif current is not None:
            sections[current] += line + "\n"
    return meta, {k: v.strip() for k, v in sections.items()}


def load_q2(items_dir: Path) -> dict[str, Q2Item]:
    """Accepted Q2 records with a question and a reference answer, keyed by draft id."""
    out = {}
    for path in sorted(Path(items_dir).glob("d*.md")):
        meta, sec = split_record(path.read_text("utf-8"))
        if meta.get("status") != "accepted":
            continue
        q, a = sec.get("Question", ""), sec.get("Reference Answer", "")
        if not q or not a:
            continue
        out[meta["draft"]] = Q2Item(
            draft=meta["draft"], topic=str(meta.get("topic", "")),
            labels=dict(meta.get("labels") or {}), family=str(meta.get("family", "")),
            question=q, answer=a, path=str(path.relative_to(REPO_ROOT))
            if path.is_relative_to(REPO_ROOT) else str(path),
        )
    return out


def load_riddles(path: Path) -> dict[str, Riddle]:
    data = yaml.safe_load(Path(path).read_text("utf-8"))
    out = {}
    for entry in data["riddles"]:
        missing = [f for f in RIDDLE_FIELDS if not str(entry.get(f, "")).strip()]
        if missing:
            raise ValueError(f"riddle {entry.get('id')}: missing {missing}")
        if not re.fullmatch(r"[A-Za-z0-9]+", entry["id"]):
            raise ValueError(f"riddle id {entry['id']!r} must be letters and digits")
        if entry["id"] in out:
            raise ValueError(f"duplicate riddle id {entry['id']}")
        out[entry["id"]] = Riddle(**{f: str(entry[f]).strip() for f in RIDDLE_FIELDS},
                                  placeholder=bool(entry.get("placeholder", False)))
    return out


def load_bank(globs: list[str], limit: int, extra: list[str] | None = None) -> list[str]:
    """Question texts the optimizer should not duplicate (first `limit`)."""
    texts = list(extra or [])
    for pattern in globs:
        for path in sorted(REPO_ROOT.glob(pattern)):
            meta, sec = split_record(path.read_text("utf-8"))
            if meta.get("status") in ("rejected", "withdrawn"):
                continue
            if sec.get("Question"):
                texts.append(sec["Question"])
    return texts[:limit]
