"""Confirm the unselected bank entries that the thinking-off screen challenged (2 more tries).

Same flow as thinkoff_probe.py (run / collect / judge / report). Entries: those challenged on
the single screening try of thinkoff_rest.py, plus any the screen left without a verdict.
An entry qualifies when at least 2 of its 3 tries (screen + these 2) are challenged.
"""

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("tr", Path(__file__).with_name("thinkoff_rest.py"))
tr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tr)
tp = tr.tp
SCREEN = "q3bank-rest-thinkoff"


def screened(bid):
    f = ROOT / "logs" / f"{SCREEN}-{bid}-t1-judge.txt"
    return f.read_text("utf-8").strip() if f.exists() else None


def confirm_entries():
    out = []
    for e in tr.rest_entries():
        v = screened(e[0])
        if v is None or v.startswith("CHALLENGE"):
            out.append(e)
    return out


def summary():
    lines, qualified = [], []
    for bid, _sid, _q, _a in confirm_entries():
        marks = [screened(bid) or "NONE"]
        for k in (1, 2):
            f = ROOT / "logs" / f"{tp.TAG}-{bid}-t{k}-judge.txt"
            marks.append(f.read_text("utf-8").strip() if f.exists() else "PENDING")
        hits = sum(m.startswith("CHALLENGE") for m in marks)
        lines.append(f"{bid} {hits}/3 " + " | ".join(m[:70] for m in marks))
        if hits >= 2:
            qualified.append(bid)
    print("\n".join(lines))
    print(f"\nqualified (>= 2 of 3 challenged): {len(qualified)}\n{' '.join(qualified)}")


tp.entries = confirm_entries
tp.TAG = "q3bank-confirm-thinkoff"
tp.TRIES = 2
tp.REPORT = ROOT / "q3/proof_bank/thinkoff_confirm_2026-12-06.md"
tp.REPLIES = ROOT / "q3/proof_bank/thinkoff_confirm_replies_2026-12-06"
tp.TITLE = "the screen-challenged unselected bank entries (confirmation tries)"

if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "run":
        tp.run()
    elif cmd == "summary":
        summary()
    else:
        {"collect": tp.collect, "judge": tp.judge, "report": tp.report}[cmd](
            rest[0] if rest else tp.latest())
