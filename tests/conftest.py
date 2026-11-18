"""Shared fixtures: throwaway copies of the repo skeleton in temp directories.

Tests never touch the real problems/ or q1/ trees.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from tools import q1
from tools.paths import DEFAULT_ROOT, RepoPaths

FIXTURES = Path(__file__).parent / "fixtures"

SKELETON = (
    "config/q1.yaml",
    "problems/_TEMPLATE.md",
    "q1/_TEMPLATE.md",
    "reference/submission_template.md",
    "reference/problems.pdf",
    "reference/18370_F26_Project.pdf",
    "reference/diversity_prompt.md",
    "reference/claude_code_handoff.md",
)


def _make_skeleton(root: Path) -> RepoPaths:
    for rel in SKELETON:
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(DEFAULT_ROOT / rel, target)
    return RepoPaths(root)


@pytest.fixture
def repo(tmp_path: Path) -> RepoPaths:
    """Config, both templates and the official submission template; no entries."""
    return _make_skeleton(tmp_path)


@pytest.fixture
def cfg() -> q1.Q1Config:
    """The real config/q1.yaml (read-only)."""
    return q1.load_config(RepoPaths(DEFAULT_ROOT))


@pytest.fixture(scope="session")
def _pristine_tree(tmp_path_factory):
    """One initialized tree for the session, plus a byte snapshot of it.

    Creating 294 files per test is slow on Windows (antivirus scans each new
    file on first read), so tests share this tree and `initialized` resets it
    to the snapshot after every test.
    """
    paths = _make_skeleton(tmp_path_factory.mktemp("initialized"))
    q1.init_entries(paths, q1.load_config(paths))
    files = {
        p.relative_to(paths.root): p.read_bytes() for p in paths.root.rglob("*") if p.is_file()
    }
    dirs = {p.relative_to(paths.root) for p in paths.root.rglob("*") if p.is_dir()}
    return paths, files, dirs


def _reset_tree(root: Path, files: dict[Path, bytes], dirs: set[Path]) -> None:
    for path in sorted(root.rglob("*"), reverse=True):  # children before parents
        rel = path.relative_to(root)
        if path.is_dir():
            if rel not in dirs:
                path.rmdir()
        elif rel not in files:
            path.unlink()
    for rel in sorted(dirs):
        (root / rel).mkdir(parents=True, exist_ok=True)
    for rel, data in files.items():
        path = root / rel
        if not path.is_file() or path.read_bytes() != data:
            path.write_bytes(data)


@pytest.fixture
def initialized(_pristine_tree):
    """A skeleton after `init`: all 147 + 147 blank entries. Reset after each test."""
    paths, files, dirs = _pristine_tree
    _reset_tree(paths.root, files, dirs)
    yield paths
    _reset_tree(paths.root, files, dirs)


@pytest.fixture
def fixtures() -> Path:
    return FIXTURES
