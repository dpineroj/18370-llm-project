"""Tests for the README live-count block (tools/readme_status.py)."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from tools import readme_status as rs


def _record(path: Path, status: str, body: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\ndraft: x\nstatus: {status}\n---\n\n{body}", encoding="utf-8")


def _tree(root: Path) -> None:
    _record(root / "q1/easy/01.md", "verified")
    _record(root / "q1/hard/01.md", "verified")
    _record(root / "q1/hard/02.md", "flagged")
    for i, s in enumerate(["accepted"] * 3 + ["rejected", "withdrawn", "draft", "answered"]):
        _record(root / f"q2/items/d{i:03}.md", s)
    _record(root / "q3/items/d001.md", "accepted")
    _record(root / "q3/items/d002.md", "rejected")
    # Not records: wrong depth, a status line outside front matter, a non-md file.
    _record(root / "q2/items/sub/d999.md", "accepted")
    (root / "q2/items/notes.md").write_text("no front matter\nstatus: accepted\n")
    (root / "q2/items/d100.txt").write_text("---\nstatus: accepted\n---\n")


def test_status_of_reads_front_matter_only() -> None:
    assert rs.status_of("---\nstatus: accepted\n---\n") == "accepted"
    assert rs.status_of("---\na: 1\n---\nstatus: accepted\n") is None
    assert rs.status_of("status: accepted\n") is None


@pytest.mark.parametrize(
    ("rel", "group"),
    [
        ("q1/medium/68.md", "q1"),
        ("q1/_pages/01.md", None),
        ("q2/items/d001.md", "q2"),
        ("q3/items/d001.md", "q3"),
        ("q2/raw/d001.md", None),
        ("q2/items/d001.py", None),
    ],
)
def test_group_of(rel: str, group: str | None) -> None:
    assert rs.group_of(rel) == group


def test_collect_and_render(tmp_path: Path) -> None:
    _tree(tmp_path)
    counts = rs.collect(tmp_path, use_git=False)
    assert counts["q1"] == {"verified": 2, "flagged": 1}
    assert counts["q2"] == {"accepted": 3, "rejected": 1, "withdrawn": 1, "draft": 1, "answered": 1}
    assert counts["q3"] == {"accepted": 1, "rejected": 1}
    block = rs.render(counts, date(2026, 12, 3))
    assert block.startswith(rs.START) and block.endswith(rs.END)
    assert "| **Q1** answer the textbook | **2 / 3** verified | 1 | n/a | 80 (78 to go) |" in block
    assert "| **Q2** model gets it right | **3** pairs | 2 | 1 rejected, 1 withdrawn |" in block
    assert "{" + "q2_ok}" not in block  # every placeholder filled


def test_main_rewrites_then_reports_current(tmp_path: Path) -> None:
    _tree(tmp_path)
    readme = tmp_path / "README.md"
    readme.write_text(f"# T\n\n{rs.START}\nSTALE-BLOCK\n{rs.END}\n\ntail\n", encoding="utf-8")
    assert rs.main(["--root", str(tmp_path), "--check"]) == 1
    assert rs.main(["--root", str(tmp_path)]) == 0
    text = readme.read_text(encoding="utf-8")
    assert text.startswith("# T\n\n") and text.endswith("\ntail\n") and "STALE-BLOCK" not in text
    assert rs.main(["--root", str(tmp_path), "--check"]) == 0
    _record(tmp_path / "q3/items/d003.md", "accepted")
    assert rs.main(["--root", str(tmp_path), "--check"]) == 1


def test_update_requires_markers() -> None:
    with pytest.raises(ValueError):
        rs.update("no markers", "x")


def test_repo_readme_has_markers() -> None:
    text = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")
    assert text.count(rs.START) == 1 and text.count(rs.END) == 1


def test_bank_row(tmp_path: Path) -> None:
    (tmp_path / "q3").mkdir()
    (tmp_path / rs.BANK).write_text("### Q3-001\n\nx\n\n### Q3-002\n### Q3-00x\n", encoding="utf-8")
    assert rs.bank_count(tmp_path) == 2
    block = rs.render(rs.collect(tmp_path, use_git=False), date(2026, 12, 3), 2)
    assert "| **2** drafted |" in block
    assert "drafted" not in rs.render(rs.collect(tmp_path, use_git=False), date(2026, 12, 3))
