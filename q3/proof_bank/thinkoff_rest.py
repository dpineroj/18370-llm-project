"""Screen the unselected Q3 bank entries on the thinking-off stand-in (user decision 2026-12-06).

Same flow as thinkoff_probe.py (run / collect / judge / report), over the bank entries that
are neither selected for the submission nor dropped in review_2026-12-03.md, one try each.
Entries challenged here are confirmed with more tries before any is considered.
"""

import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("tp", Path(__file__).with_name("thinkoff_probe.py"))
tp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tp)


def rest_entries():
    sel = json.loads((ROOT / "q3/proof_bank/submission_selection.json").read_text("utf-8"))
    bank = (ROOT / "q3/all_q3_questions.md").read_text("utf-8")
    review = (ROOT / "q3/proof_bank/review_2026-12-03.md").read_text("utf-8")
    drops = set(re.findall(r"^\| (Q3-\d+) \|.*\| drop", review, re.M))
    chosen = {e["bank_id"] for e in sel["entries"]}
    return [(i, "-", q, a) for i, q, a, _t in tp.read_fields(bank, 3)
            if i not in chosen | drops]


tp.entries = rest_entries
tp.TAG = "q3bank-rest-thinkoff"
tp.TRIES = 1
tp.REPORT = ROOT / "q3/proof_bank/thinkoff_rest_2026-12-06.md"
tp.REPLIES = ROOT / "q3/proof_bank/thinkoff_rest_replies_2026-12-06"
tp.TITLE = "the unselected bank entries"

if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "run":
        tp.run()
    else:
        {"collect": tp.collect, "judge": tp.judge, "report": tp.report}[cmd](
            rest[0] if rest else tp.latest())
