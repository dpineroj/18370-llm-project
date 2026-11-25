"""Filesystem layout of the repository.

Every path the tools read or write comes from :class:`RepoPaths`, so tests can
point the whole toolchain at a temporary directory.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

TIERS: tuple[str, ...] = ("easy", "medium", "hard")
"""Problem tiers in submission order."""

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
"""The repository that contains this package."""


def entry_filename(number: int) -> str:
    """File name for problem ``number`` within a tier: ``7 -> "07.md"``."""
    return f"{number:02d}.md"


@dataclass(frozen=True)
class RepoPaths:
    root: Path
    section: str = "q2"

    @classmethod
    def default(cls) -> RepoPaths:
        return cls(DEFAULT_ROOT)

    # Official course files (read-only)
    @property
    def reference_dir(self) -> Path:
        return self.root / "reference"

    @property
    def problems_pdf(self) -> Path:
        return self.reference_dir / "problems.pdf"

    @property
    def submission_template(self) -> Path:
        return self.reference_dir / "submission_template.md"

    # Configuration
    @property
    def config_file(self) -> Path:
        return self.root / "config" / "q1.yaml"

    # Problem transcriptions
    @property
    def problems_dir(self) -> Path:
        return self.root / "problems"

    @property
    def problem_template(self) -> Path:
        return self.problems_dir / "_TEMPLATE.md"

    @property
    def pages_dir(self) -> Path:
        return self.problems_dir / "_pages"

    def problem_file(self, tier: str, number: int) -> Path:
        return self.problems_dir / tier / entry_filename(number)

    # Q1 answer records
    @property
    def answers_dir(self) -> Path:
        return self.root / "q1"

    @property
    def answer_template(self) -> Path:
        return self.answers_dir / "_TEMPLATE.md"

    def answer_file(self, tier: str, number: int) -> Path:
        return self.answers_dir / tier / entry_filename(number)

    # Verification scripts, one per problem
    @property
    def verify_dir(self) -> Path:
        return self.root / "verify"

    def verify_script(self, tier: str, number: int) -> Path:
        return self.verify_dir / tier / f"{number:02d}.py"

    # Generated output
    @property
    def build_dir(self) -> Path:
        return self.root / "build"

    @property
    def q1_section_file(self) -> Path:
        return self.build_dir / "q1_section.md"

    def rel(self, path: Path) -> str:
        """``path`` relative to the repo root, with forward slashes (for messages)."""
        try:
            return path.relative_to(self.root).as_posix()
        except ValueError:
            return str(path)
