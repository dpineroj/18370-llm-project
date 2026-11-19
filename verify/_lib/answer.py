"""Helpers that bind verifier checks back to the submitted Final Answer."""

from __future__ import annotations

import math
import re
import sys
from collections.abc import Iterable, Sequence
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools import schema  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

_NUMBER = re.compile(r"(?<![A-Za-z])[-+]?\s*(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?")


def final_answer_text(tier: str, number: int, *, root: Path | None = None) -> str:
    """Read the current answer record and return its `## Final Answer` text."""
    paths = RepoPaths(root or Path(__file__).resolve().parents[2])
    path = paths.answer_file(tier, number)
    try:
        entry = schema.parse_entry(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, schema.EntryParseError) as exc:
        raise ValueError(f"cannot read {paths.rel(path)}: {exc}") from exc
    sections, issues = schema.answer_sections(entry, paths.rel(path))
    if sections is None or any(issue.is_error for issue in issues):
        messages = "; ".join(issue.message for issue in issues) or "missing sections"
        raise ValueError(f"cannot parse {paths.rel(path)}: {messages}")
    return sections["Final Answer"].text


def extract_numbers(text: str) -> list[float]:
    """Return decimal/scientific-notation numbers appearing in text, in order."""
    return [float(match.group(0).replace(" ", "")) for match in _NUMBER.finditer(text)]


def numbers_match(actual: float, expected: float, *, rtol: float, atol: float) -> bool:
    return math.isclose(actual, expected, rel_tol=rtol, abs_tol=atol)


def missing_expected_numbers(
    actual: Sequence[float],
    expected: Iterable[float],
    *,
    rtol: float = 1e-9,
    atol: float = 1e-12,
    ordered: bool = False,
) -> list[float]:
    """Expected values that do not appear in the parsed answer numbers."""
    missing: list[float] = []
    start = 0
    for value in expected:
        found = None
        for index, candidate in enumerate(actual[start:], start=start):
            if numbers_match(candidate, value, rtol=rtol, atol=atol):
                found = index
                break
        if found is None:
            missing.append(float(value))
        elif ordered:
            start = found + 1
    return missing


def check_final_answer_numbers(
    checks,
    tier: str,
    number: int,
    expected: Iterable[float],
    *,
    name: str = "Final Answer contains computed numeric values",
    rtol: float = 1e-9,
    atol: float = 1e-12,
    ordered: bool = False,
    root: Path | None = None,
) -> bool:
    """Record a check that computed values are present in the submitted answer."""
    answer = final_answer_text(tier, number, root=root)
    actual_numbers = extract_numbers(answer)
    expected_numbers = [float(value) for value in expected]
    missing_numbers = missing_expected_numbers(
        actual_numbers, expected_numbers, rtol=rtol, atol=atol, ordered=ordered
    )
    detail = (
        f"found {len(actual_numbers)} numbers; missing {missing_numbers[:6]}"
        if missing_numbers
        else f"matched {len(expected_numbers)} expected numbers"
    )
    return checks.check(name, not missing_numbers, detail)
