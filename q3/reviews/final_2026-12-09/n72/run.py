"""Q3 with round 5 added (72 questions), 2026-12-09 evening.

diversity: official prompt (reference/diversity_prompt.md) on the exact Q3 text of
submission_claude_fc.md, three independent runs (div1..div3).
wellformed: the run_checks.py audit prompt on the nine new entries Q3-064..Q3-072 (wf_new).
Model gpt-5.4, reasoning high, via run_checks.ask (cached replies).
"""
import importlib.util, re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rc", ROOT / "q3/reviews/final_2026-12-09/run_checks.py")
rc = importlib.util.module_from_spec(spec); spec.loader.exec_module(rc); rc.OUT = OUT
ref = (ROOT / "reference/diversity_prompt.md").read_text("utf-8")
prompt = re.search(r"````\n(.*?)````", ref, re.S).group(1).split("<paste your questions here")[0]
sub = (ROOT / "submission_claude_fc.md").read_text("utf-8")
sec = sub[sub.index("## Question 3"):sub.index("## Submission checklist")]
rows = re.findall(r"\n### (Q3-\d+)\n\n\*\*Question:\*\*\n(.*?)\n\*\*Correct Answer:\*\*\n(.*?)\n\*\*Topic:\*\*", sec, re.S)
assert len(rows) == 72, len(rows)
full = prompt + "\n".join(f"{i}. {q.strip()}\n" for i, (_, q, _) in enumerate(rows, 1))
(OUT / "diversity_input.md").write_text(full, "utf-8")
new = [r for r in rows if int(r[0][3:]) >= 64]
wf = rc.AUDIT + "".join(f"\n=== {i} ===\nQUESTION:\n{q.strip()}\n\nGIVEN ANSWER:\n{a.strip()}\n" for i, q, a in new)
jobs = [(full, f"div{k}") for k in (1, 2, 3)] + [(wf, "wf_new")]
with ThreadPoolExecutor(4) as ex:
    for (_, name), text in zip(jobs, ex.map(lambda j: rc.ask(*j), jobs)):
        print(f"== {name}"); print(text if name == "wf_new" else "\n".join(text.splitlines()[:28]))
