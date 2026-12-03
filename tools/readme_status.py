"""Regenerate the live-count block of README.md (status table and pipeline map).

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


MERMAID = """\
```mermaid
flowchart LR
  REF[/"reference/: course spec, problem PDF, diversity prompt<br/>\
read by every lane, never edited"/]

  subgraph Q1["Q1: answer the textbook (need 80)"]
    direction LR
    A1["Transcribe<br/>from PDF"]
    A2["Double-check<br/>transcription"]
    A3["Solver A<br/>worked answer"]
    A4["Solver B<br/>blind, must agree"]
    A5["Red team<br/>attack it"]
    A6["Verify script<br/>checks can fail"]
    A7["Bind hashes<br/>SHA-256 seal"]
    A8["Verified<br/>{q1_ok} / {q1_total}"]
    A1 --> A2 --> A3 --> A4 --> A5 --> A6 --> A7 --> A8
  end

  subgraph Q2["Q2: model gets it right (need 60)"]
    direction LR
    B1["Draft screen<br/>diversity dup check"]
    B2["Generator<br/>2 solvers"]
    B3["20-seed gate<br/>must agree"]
    B4["Freeze<br/>hash prompt"]
    B5["Single shot<br/>1 reply, as-is"]
    B6["Grade<br/>vs reference"]
    B7["Red team<br/>+ blind solve"]
    B8["Accept Q2-NNN<br/>{q2_ok} accepted"]
    B9["Diversity<br/>whole set"]
    BX(["rejected {q2_rej} · withdrawn {q2_wd}<br/>duplicate, solvers disagree,<br/>\
wrong answer, malformed, cluster"])
    B1 --> B2 --> B3 --> B4 --> B5 --> B6 --> B7 --> B8 --> B9
  end

  subgraph Q3["Q3: model gets it wrong (need 30)"]
    direction LR
    C1["Generator<br/>2 solvers"]
    C2["20-seed gate<br/>must agree"]
    C3["Freeze<br/>hash prompt"]
    C4["Baseline<br/>1 reply, as-is"]
    C5{{"Wrong?"}}
    C6["Red team<br/>+ blind solve"]
    C7["Accept Q3-NNN<br/>{q3_ok} accepted"]
    CX(["baseline right: rejected {q3_rej}<br/>well-formed ones reused in Q2"])
    C1 --> C2 --> C3 --> C4 --> C5 -->|yes| C6 --> C7
  end

  BUILD[["Build submission .md<br/>python -m tools build"]]
  RAIL["Shared machinery: python -m tools CLI · YAML + Markdown records<br/>\
Git history · SHA-256 seals · verify/_lib checks · validate · pytest + ruff"]

  REF --> Q1 & Q2 & Q3
  A8 & B9 & C7 --> BUILD
  RAIL -.- BUILD
  A4 -. disagree: re-solve .-> A3
  A5 -. flaw: re-solve .-> A3
  B1 & B3 -.-> BX
  B6 -. wrong .-> BX
  B7 -. malformed .-> BX
  B9 -. cluster .-> BX
  C5 -. no .-> CX
  CX -. reuse .-> B4

  classDef ok fill:#4fb3e8,stroke:#4fb3e8,color:#06233a,font-weight:bold
  classDef rej fill:#fff4ec,stroke:#ff7a1a,color:#b34700,stroke-dasharray:6 5
  classDef rail fill:#f2f7fb,stroke:#c9d6e3,color:#10223a
  class A8,B8,C7,BUILD ok
  class BX,CX rej
  class REF,RAIL rail
```"""


def render(counts: Counts, today: date) -> str:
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
    mermaid = MERMAID
    for key, value in v.items():
        mermaid = mermaid.replace("{" + key + "}", str(value))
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
        "decides correctness, well-formedness and diversity.",
        "",
        "### Pipeline map",
        "",
        "Solid arrows: work flows forward. Blue boxes: accepted, with a permanent ID.",
        "Dashed arrows and orange boxes: rejected, withdrawn or sent back.",
        "",
        mermaid,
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
    new = update(old, render(collect(args.root), date.today()))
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
