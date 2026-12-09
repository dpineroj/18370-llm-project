"""Screen the round-2 bank (q3/round2/questions.md) on the thinking-off stand-in, 3 tries each.

Usage: screen.py [--round roundN] run|collect|judge|report [batch]   (default round2)
Same flow as q3/proof_bank/thinkoff_probe.py: run (your key) / collect / judge (Opus, plan) / report.
"""

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROUND = "round2"
if len(sys.argv) > 2 and sys.argv[1] == "--round":
    ROUND = sys.argv[2]
    del sys.argv[1:3]
R = ROUND.removeprefix("round")
spec = importlib.util.spec_from_file_location("tp", ROOT / "q3/proof_bank/thinkoff_probe.py")
tp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tp)


def round2_entries():
    bank = (ROOT / f"q3/{ROUND}/questions.md").read_text("utf-8")
    return [(i, "-", q, a) for i, q, a, _t in tp.read_fields(bank, 3)]


tp.entries = round2_entries
tp.TAG = f"q3r{R}-thinkoff"
tp.TRIES = 3
tp.REPORT = ROOT / f"q3/{ROUND}/screen_report.md"
tp.REPLIES = ROOT / f"q3/{ROUND}/replies"
tp.TITLE = f"the round-{R} bank"

if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "run":
        tp.run()
    else:
        {"collect": tp.collect, "judge": tp.judge, "report": tp.report}[cmd](
            rest[0] if rest else tp.latest())
