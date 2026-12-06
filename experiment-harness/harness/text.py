"""Text helpers: prompt templates, JSON extraction, and the mechanical given-values check."""

from __future__ import annotations

import json
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path

PLACEHOLDER = re.compile(r"\{\{(\w+)\}\}")

# Unsigned numbers not glued to an identifier (x_1, \omega_2 and the like are skipped).
NUMBER = re.compile(r"(?<![A-Za-z_\\\d.])\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def render(template: str, **values: object) -> str:
    """Fill {{name}} placeholders; every placeholder must be given and every value used."""
    names = set(PLACEHOLDER.findall(template))
    missing, unused = names - values.keys(), values.keys() - names
    if missing or unused:
        raise KeyError(f"template placeholders missing={sorted(missing)} unused={sorted(unused)}")
    return PLACEHOLDER.sub(lambda m: str(values[m.group(1)]), template)


def load_template(prompts_dir: Path, name: str) -> str:
    return (Path(prompts_dir) / name).read_text("utf-8")


def extract_json(text: str) -> dict:
    """Parse a JSON object from a reply: the whole text, else the first balanced {...}."""
    text = text.strip()
    try:
        obj = json.loads(text)
        if isinstance(obj, dict):
            return obj
    except json.JSONDecodeError:
        pass
    start = text.find("{")
    while start != -1:
        depth, in_str, esc = 0, False, False
        for i in range(start, len(text)):
            c = text[i]
            if in_str:
                if esc:
                    esc = False
                elif c == "\\":
                    esc = True
                elif c == '"':
                    in_str = False
            elif c == '"':
                in_str = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    try:
                        obj = json.loads(text[start:i + 1])
                        if isinstance(obj, dict):
                            return obj
                    except json.JSONDecodeError:
                        pass
                    break
        start = text.find("{", start + 1)
    raise ValueError("no JSON object found in reply")


def numbers(text: str) -> set[Decimal]:
    """The set of numeric values written in the text (0.50 and 0.5 are the same value)."""
    out = set()
    for m in NUMBER.finditer(text):
        try:
            out.add(Decimal(m.group(0)).normalize())
        except InvalidOperation:
            continue
    return out


def missing_givens(base: str, variant: str) -> list[str]:
    """Numeric values in the base question that do not appear anywhere in the variant."""
    return sorted(str(v) for v in numbers(base) - numbers(variant))


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def contains_quote(text: str, quote: str) -> bool:
    """True if `quote` appears in `text`, ignoring whitespace and case."""
    return bool(quote.strip()) and squash(quote) in squash(text)


# Phrases that warn the reader about a trap. The question must state the decisive fact plainly
# and leave the reader to use it; any of these means it is pointing at the trap instead.
HINT_PATTERNS = (
    r"short-?cut", r"\btraps?\b", r"memori[sz]", r"\bpitfall", r"\bcaution",
    r"be careful", r"\bbeware\b", r"common (?:mistake|error|misconception)", r"\btempting\b",
    r"\bnaive(?:ly)?\b", r"do(?:es)? not (?:apply|carry over|hold here)",
    r"doesn'?t (?:apply|carry over|hold here)", r"\bunlike the (?:classic|usual|familiar)",
    r"\bcontrary to\b", r"\bdo not assume\b", r"\bdon'?t assume\b",
)


def hint_phrases(text: str) -> list[str]:
    """Warning phrases found in `text` (case-insensitive), in pattern order."""
    out = []
    for p in HINT_PATTERNS:
        m = re.search(p, text, re.I)
        if m:
            out.append(m.group(0))
    return out
