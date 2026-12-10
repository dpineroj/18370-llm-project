"""Official diversity prompt on the Q2 (493) and Q3 (61) sets after the scope cut, 2026-12-09.

Builds the prompt from reference/diversity_prompt.md plus the exact question text of
submission_claude_fc.md, the same way as q3/reviews/final_2026-12-09/rerun_div/run.py.
Q2: two runs (q2_div1, q2_div2). Q3: three runs (q3_div1..q3_div3).
After the B1 withdrawal (458 Q2): `python diversity_after_cut.py q2b` runs q2b_div1, q2b_div2.
gpt-5.4, reasoning high, via the cached ask() of run_checks.py.
"""

import importlib.util
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location(
    "rc", ROOT / "q3/reviews/final_2026-12-09/run_checks.py")
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)
rc.OUT = HERE / "diversity"
rc.OUT.mkdir(exist_ok=True)

ref = (ROOT / "reference/diversity_prompt.md").read_text("utf-8")
PROMPT = re.search(r"````\n(.*?)````", ref, re.S).group(1).split("<paste your questions here")[0]
SUB = (ROOT / "submission_claude_fc.md").read_text("utf-8")


def section(start, end, label, n):
    sec = SUB[SUB.index(start):SUB.index(end)]
    qs = re.findall(rf"\n### {label}-\d+\n\n\*\*Question:\*\*\n(.*?)\n\*\*", sec, re.S)
    assert len(qs) == n, (label, len(qs))
    text = PROMPT + "\n".join(f"{i}. {q.strip()}\n" for i, q in enumerate(qs, 1))
    (rc.OUT / f"{label.lower()}_input.md").write_text(text, "utf-8")
    return text


if sys.argv[1:] == ["q2b"]:
    q2 = section("## Question 2", "## Question 3", "Q2", 458)
    jobs = [(q2, "q2b_div1"), (q2, "q2b_div2")]
else:
    q2 = section("## Question 2", "## Question 3", "Q2", 493)
    q3 = section("## Question 3", "## Submission checklist", "Q3", 61)
    jobs = [(q2, "q2_div1"), (q2, "q2_div2"), (q3, "q3_div1"), (q3, "q3_div2"), (q3, "q3_div3")]
with ThreadPoolExecutor(len(jobs)) as ex:
    for (_, name), text in zip(jobs, ex.map(lambda j: rc.ask(*j), jobs), strict=True):
        print(f"== {name}")
        print("\n".join(text.splitlines()[:30]))
