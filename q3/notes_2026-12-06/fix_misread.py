"""Correct a record the automatic reader misgraded as wrong: graded correct, rejected.

Usage: python q3/notes_2026-12-06/fix_misread.py dNNN "answers" "reason" [recorded_try_stem]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools import q2  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402
from tools.q1 import write_entry  # noqa: E402

draft, answers, reason = sys.argv[1:4]
r = q2._load(RepoPaths(ROOT, "q3"), draft)
assert r.meta["status"] == "answered" and r.meta["grade"]["correct"] is False
r.meta["status"] = "rejected"
r.meta["grade"]["correct"] = True
r.meta["grade"]["method"] = ("manual comparison of the recorded reply's final answer with the "
                             "verified reference answer (automatic reader misread it)")
old = r.meta["notes"]
new = re.sub(r"wrong on try \d+ of \d+ \(.*?\], reference [^)]*\)",
             f"correct on all tries {answers} by hand check; {reason}", old)
assert new != old
r.meta["notes"] = new
q2._set_section(r, "Grading",
                "The recorded reply's final answer agrees with the verified reference answer.")
write_entry(r.path, r.entry)
print(f"{draft}: graded correct, rejected")
