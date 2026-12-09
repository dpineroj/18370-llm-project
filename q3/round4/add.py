"""Add reviewed round-4 qualifiers to the Q3 submission selection (2026-12-09).

Usage (repo root): python q3/round4/add.py R4-009:A8,B2,C2,D1:substantive [R4-...] ...
Each argument is BANK_ID:labels:miss. Pins q3/round4/questions.md by its LF hash in
extra_banks and appends entries numbered after the last one. Refuses an ID without
a WELL-FORMED red-team verdict and an agreeing blind solve in q3/round4/review.
"""

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEL = ROOT / "q3/proof_bank/submission_selection.json"
BANK = "q3/round4/questions.md"
MODELS = [
    {"model": "Claude Opus 5.5 (claude -p; round-4 authoring: question, reference answer, "
              "independent check script, 2026-12-09)", "version": "claude-opus-5-5"},
    {"model": "Claude Sonnet 5 (claude -p, thinking off via MAX_THINKING_TOKENS=0; stand-in "
              "screen, up to 3 tries; first-pass judge)", "version": "claude-sonnet-5"},
    {"model": "Claude Opus 5.5 (claude -p; final judge, red team, blind solve, 2026-12-09)",
     "version": "claude-opus-5-5"},
    {"model": "Claude Opus 5.5 (Claude Code; selection, labels and miss tags, 2026-12-09)",
     "version": "claude-opus-5-5"},
]


def main(args):
    d = json.loads(SEL.read_text("utf-8"))
    text = (ROOT / BANK).read_text("utf-8")
    d["extra_banks"][BANK] = hashlib.sha256(text.encode()).hexdigest()
    have = {e["bank_id"] for e in d["entries"]}
    n = int(d["entries"][-1]["submission_id"].split("-")[1])
    for arg in args:
        bid, labels, miss = arg.split(":")
        labels = labels.split(",")
        assert len(labels) == 4 and miss in ("substantive", "last-digit"), arg
        assert f"### {bid}\n" in text, f"{bid} not in {BANK}"
        red = (ROOT / f"q3/round4/review/red_{bid}.md").read_text("utf-8")
        assert "VERDICT: WELL-FORMED" in red, f"{bid}: red team not WELL-FORMED"
        judge = (ROOT / f"q3/round4/review/judge_{bid}.md").read_text("utf-8")
        assert judge.startswith("SOLVED"), f"{bid}: blind solve disagrees with the reference"
        if bid in have:
            print(f"{bid} already selected")
            continue
        n += 1
        d["entries"].append({"bank_id": bid, "submission_id": f"Q3-{n:03d}",
                             "labels": labels, "miss": miss, "models": MODELS})
        print(f"{bid} -> Q3-{n:03d}")
    SEL.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", "utf-8", newline="\n")


if __name__ == "__main__":
    main(sys.argv[1:])
