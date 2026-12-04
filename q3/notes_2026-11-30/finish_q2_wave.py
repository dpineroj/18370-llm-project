"""Record grades, reviews and well-formedness for a reviewed Q2 wave of generated drafts.

Usage (repo root): python q3/notes_2026-11-30/finish_q2_wave.py <review_dir> dNNN=ok|wrong ...
Each draft argument is dNNN=ok or dNNN=wrong. Only for drafts whose red-team review found no defect
and whose blind solve agreed with the reference (checked by hand beforehand).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools import q2  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402
from tools.q1 import write_entry  # noqa: E402

paths = RepoPaths(ROOT, "q2")
review_dir = sys.argv[1]
AUTHOR = {"model": "Claude Opus 5.5 (Claude Code; wrote generator and reference)",
          "version": "claude-opus-5-5", "effort": "medium",
          "tools": ["Python", "SymPy", "SciPy", "mpmath"]}
REVIEWER = {"model": "Claude Opus 5.5 (claude -p; blind solve and red-team review)",
            "version": "claude-opus-5-5", "effort": None, "tools": []}
for arg in sys.argv[2:]:
    draft, verdict = arg.split("=")
    rec = q2._load(paths, draft)
    m = rec.meta
    assert m["status"] == "answered", (draft, m["status"])
    # Guard (2026-12-03, d604): never summarize a review as "no defect" when it says otherwise.
    red = (ROOT / review_dir / f"red_{draft}.md").read_text(encoding="utf-8")
    assert not re.search(r"^\*\*Malformed|^\*\*\(?[a-e]\)?[^*\n]{0,60}: *FAIL", red, re.M), (
        f"{draft}: red-team review reports a defect; reject instead"
    )
    m["solved_by"] = [AUTHOR] + [e for e in m["solved_by"] if e != AUTHOR]
    if REVIEWER not in m["solved_by"]:
        m["solved_by"].append(REVIEWER)
    m["reviews"] = {
        "red_team": f"Claude Opus 5.5 (fresh claude -p, no tools): no defect on (a)-(e), reference "
                    f"confirmed. See {review_dir}/red_{draft}.md.",
        "blind_second_model": f"Claude Opus 5.5 (fresh claude -p, no tools, question text only): "
                              f"agrees with the reference. See {review_dir}/blind_{draft}.md.",
    }
    m["wellformed"] = {k: "pass" for k in m["wellformed"]}
    ok = verdict == "ok"
    m["grade"].update(correct=ok, method="manual comparison of the single-shot final answer "
                      "with the verified reference answer",
                      graded_by="Claude Opus 5.5 (Claude Code)")
    q2._set_section(rec, "Grading", "The model's final answer agrees with the verified reference "
                    "answer." if ok else "The model's final answer differs from the verified "
                    "reference answer.")
    if not ok:
        m["status"] = "rejected"
    write_entry(rec.path, rec.entry)
    print(draft, "correct" if ok else "rejected")
