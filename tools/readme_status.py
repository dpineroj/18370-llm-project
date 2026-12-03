"""Regenerate the live-count block of README.md (the status table).

The block sits between ``<!-- pipeline-map:start -->`` and
``<!-- pipeline-map:end -->``. Every number in it is computed from the
``status:`` field of the record files, so it cannot go stale:

    python -m tools.readme_status          # rewrite README.md if counts changed
    python -m tools.readme_status --check  # exit 1 if README.md is stale

Counts come from the git index (exactly what the next commit holds), falling
back to the working tree outside git. The pre-commit hook in ``.githooks/``
runs this on every commit; the ``readme-status`` GitHub workflow runs it on
every push to master. Standard library only, so the hook needs no virtualenv.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

START = "<!-- pipeline-map:start -->"
END = "<!-- pipeline-map:end -->"
STATUS_RE = re.compile(r"^status:\s*([A-Za-z_]+)\s*$", re.MULTILINE)
DATE_RE = re.compile(r"last refreshed \d{4}-\d{2}-\d{2}")
TIERS = ("easy", "medium", "hard")
PENDING = ("draft", "sent", "answered")
GROUPS = ("q1", "q2", "q3")
BANK = "q3/all_q3_questions.md"
BANK_RE = re.compile(r"^### Q3-\d+\s*$", re.MULTILINE)

Counts = dict[str, Counter[str]]


def status_of(text: str) -> str | None:
    """The ``status:`` value from a record's YAML front matter, if any."""
    if not text.startswith("---"):
        return None
    head = text[3:].split("\n---", 1)[0]
    match = STATUS_RE.search(head)
    return match.group(1) if match else None


def group_of(rel: str) -> str | None:
    """Which part a repo-relative record path belongs to, or None."""
    parts = rel.split("/")
    if len(parts) != 3 or not parts[2].endswith(".md"):
        return None
    if parts[0] == "q1" and parts[1] in TIERS:
        return "q1"
    if parts[0] in ("q2", "q3") and parts[1] == "items":
        return parts[0]
    return None


def _empty() -> Counts:
    return {g: Counter() for g in GROUPS}


def _from_index(root: Path) -> Counts | None:
    try:
        top = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=root,
            capture_output=True,
            text=True,
            check=True,
            timeout=60,
        ).stdout.strip()
        if Path(top).resolve() != root.resolve():
            return None  # root is not a repository top level (e.g. a nested folder)
        listing = subprocess.run(
            ["git", "ls-files", "-s", "--", "q1", "q2/items", "q3/items"],
            cwd=root,
            capture_output=True,
            text=True,
            check=True,
            timeout=60,
        ).stdout
        entries = []
        for line in listing.splitlines():
            meta, _, rel = line.partition("\t")
            group = group_of(rel)
            if group:
                entries.append((group, meta.split()[1]))
        blobs = subprocess.run(
            ["git", "cat-file", "--batch"],
            cwd=root,
            input="".join(sha + "\n" for _, sha in entries).encode(),
            capture_output=True,
            check=True,
            timeout=120,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    counts = _empty()
    pos = 0
    for group, _ in entries:
        header_end = blobs.index(b"\n", pos)
        size = int(blobs[pos:header_end].split()[2])
        body = blobs[header_end + 1 : header_end + 1 + size]
        pos = header_end + 1 + size + 1
        status = status_of(body.decode("utf-8", errors="replace"))
        if status:
            counts[group][status] += 1
    return counts


def _from_disk(root: Path) -> Counts:
    counts = _empty()
    for path in root.glob("q*/*/*.md"):
        group = group_of(path.relative_to(root).as_posix())
        if group:
            status = status_of(path.read_text(encoding="utf-8", errors="replace"))
            if status:
                counts[group][status] += 1
    return counts


def collect(root: Path, *, use_git: bool = True) -> Counts:
    """Record counts by status: from the git index when possible, else from disk."""
    found = _from_index(root) if use_git else None
    return found if found is not None else _from_disk(root)


def _need(n: int, need: int) -> str:
    return f"{need} (met)" if n >= need else f"{need} ({need - n} to go)"


def bank_count(root: Path) -> int | None:
    """Entries in the Q3 question bank: staged copy if tracked, else the working file."""
    try:
        staged = subprocess.run(
            ["git", "show", f":{BANK}"],
            cwd=root,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
        if staged.returncode == 0:
            return len(BANK_RE.findall(staged.stdout))
    except (OSError, subprocess.SubprocessError):
        pass
    path = root / BANK
    if not path.exists():
        return None
    return len(BANK_RE.findall(path.read_text(encoding="utf-8")))


def render(counts: Counts, today: date, bank: int | None = None) -> str:
    """The whole generated block, markers included."""
    q1, q2, q3 = counts["q1"], counts["q2"], counts["q3"]
    v = {
        "q1_ok": q1["verified"],
        "q1_total": sum(q1.values()),
        "q2_ok": q2["accepted"],
        "q2_rej": q2["rejected"],
        "q2_wd": q2["withdrawn"],
        "q3_ok": q3["accepted"],
        "q3_rej": q3["rejected"],
    }
    q2_wait = sum(q2[s] for s in PENDING)
    q3_wait = sum(q3[s] for s in PENDING)
    rows = [
        (
            "**Q1** answer the textbook",
            f"**{v['q1_ok']} / {v['q1_total']}** verified",
            str(v["q1_total"] - v["q1_ok"]),
            "n/a",
            _need(v["q1_ok"], 80),
        ),
        (
            "**Q2** model gets it right",
            f"**{v['q2_ok']}** pairs",
            str(q2_wait),
            f"{v['q2_rej']} rejected, {v['q2_wd']} withdrawn",
            _need(v["q2_ok"], 60),
        ),
        (
            "**Q3** model gets it wrong",
            f"**{v['q3_ok']}** questions",
            str(q3_wait),
            f"{v['q3_rej']} rejected (mostly baseline-correct)",
            _need(v["q3_ok"], 30),
        ),
    ]
    if bank is not None:
        rows.append(
            (
                "**Q3 bank** hard questions (`q3/all_q3_questions.md`)",
                f"**{bank}** drafted",
                "independent review pending",
                "n/a",
                "counted above once accepted",
            )
        )
    lines = [
        START,
        "<!-- Generated by `python -m tools.readme_status`; "
        "edits inside this block are overwritten. -->",
        "",
        "## Status at a glance",
        "",
        f"_Live counts, last refreshed {today.isoformat()}._",
        "",
        "| Part | Accepted | In progress | Rejected / withdrawn | 85% threshold |",
        "|---|---|---|---|---|",
        *("| " + " | ".join(row) + " |" for row in rows),
        "",
        "Counts come from the `status:` field of every committed record in `q1/`,",
        "`q2/items/` and `q3/items/`, regenerated on each commit. Official grading",
        "decides correctness, well-formedness and diversity. The Q3 bank row counts the",
        "`### Q3-NNN` entries in `q3/all_q3_questions.md` (staged copy if tracked).",
        END,
    ]
    return "\n".join(lines)


def update(text: str, block: str) -> str:
    """Replace the marked block in ``text`` with ``block``."""
    start, end = text.find(START), text.find(END)
    if start == -1 or end < start:
        raise ValueError(f"README.md must contain {START} ... {END}")
    return text[:start] + block + text[end + len(END) :]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Refresh the README pipeline-map counts.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--check", action="store_true", help="exit 1 if README.md is stale")
    args = parser.parse_args(argv)

    readme = args.root / "README.md"
    old = readme.read_text(encoding="utf-8")
    new = update(old, render(collect(args.root), date.today(), bank_count(args.root)))
    # A new date alone is not a change: only rewrite when a count moved.
    if DATE_RE.sub("", new) == DATE_RE.sub("", old):
        print("README.md counts are current.")
        return 0
    if args.check:
        print("README.md counts are stale: run python -m tools.readme_status", file=sys.stderr)
        return 1
    readme.write_text(new, encoding="utf-8", newline="\n")
    print("README.md counts updated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
