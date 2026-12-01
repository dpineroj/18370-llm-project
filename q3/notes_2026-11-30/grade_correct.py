"""Record a correct Sonnet baseline answer: grade, provenance, status rejected.

Usage (from the repo root): python q3/notes_2026-11-30/grade_correct.py d116 d117 ...
Only for drafts whose single-shot final answer was checked by hand to equal the reference.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools import q2  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402
from tools.q1 import write_entry  # noqa: E402

paths = RepoPaths(Path(__file__).resolve().parents[2], "q3")
AUTHOR = {"model": "Claude Opus 5.5 (Claude Code; wrote generator and reference)",
          "version": "claude-opus-5-5", "effort": "medium",
          "tools": ["Python", "SymPy", "SciPy", "mpmath"]}
for draft in sys.argv[1:]:
    rec = q2._load(paths, draft)
    m = rec.meta
    assert m["status"] == "answered", (draft, m["status"])
    if AUTHOR not in m["solved_by"]:
        m["solved_by"] = [AUTHOR] + m["solved_by"]
    m["grade"].update(correct=True,
                      method="manual comparison of the single-shot final answer with the "
                             "verified reference answer",
                      graded_by="Claude Opus 5.5 (Claude Code)")
    m["notes"] = (f"Baseline: Claude Sonnet via claude -p, sent once "
                  f"(logs/q3-{draft}-sonnet.json).")
    m["status"] = "rejected"
    q2._set_section(rec, "Grading", "The baseline's final answer agrees with the verified "
                                    "reference answer.")
    write_entry(rec.path, rec.entry)
    print(draft, "graded correct -> rejected")
