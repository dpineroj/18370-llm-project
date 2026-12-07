"""Screen the round-2 bank (q3/round2/questions.md) on the thinking-off stand-in, 3 tries each.

Same flow as q3/proof_bank/thinkoff_probe.py: run (your key) / collect / judge (Opus, plan) / report.
"""

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("tp", ROOT / "q3/proof_bank/thinkoff_probe.py")
tp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tp)


def round2_entries():
    bank = (ROOT / "q3/round2/questions.md").read_text("utf-8")
    return [(i, "-", q, a) for i, q, a, _t in tp.read_fields(bank, 3)]


tp.entries = round2_entries
tp.TAG = "q3r2-thinkoff"
tp.TRIES = 3
tp.REPORT = ROOT / "q3/round2/screen_report.md"
tp.REPLIES = ROOT / "q3/round2/replies"
tp.TITLE = "the round-2 bank"

if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "run":
        tp.run()
    else:
        {"collect": tp.collect, "judge": tp.judge, "report": tp.report}[cmd](
            rest[0] if rest else tp.latest())
