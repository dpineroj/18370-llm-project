"""Two more official diversity-prompt runs on the final 63 Q3 questions (2026-12-09).

Input is built from submission_claude_fc.md itself (the exact text being submitted), numbered
1..63, after the official prompt from reference/diversity_prompt.md. Same model and settings as
diversity.md (gpt-5.4, reasoning high) via run_checks.ask. Replies cached as run1/run2.
"""
import importlib.util, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rc", ROOT / "q3/reviews/final_2026-12-09/run_checks.py")
rc = importlib.util.module_from_spec(spec); spec.loader.exec_module(rc); rc.OUT = OUT
ref = (ROOT / "reference/diversity_prompt.md").read_text("utf-8")
prompt = re.search(r"````\n(.*?)````", ref, re.S).group(1)
prompt = prompt.split("<paste your questions here")[0]
sub = (ROOT / "submission_claude_fc.md").read_text("utf-8")
sec = sub[sub.index("## Question 3"):sub.index("## Submission checklist")]
qs = re.findall(r"\n### Q3-\d+\n\n\*\*Question:\*\*\n(.*?)\n\*\*Correct Answer:\*\*", sec, re.S)
assert len(qs) == 63, len(qs)
full = prompt + "\n".join(f"{i}. {q.strip()}\n" for i, q in enumerate(qs, 1))
(OUT / "input.md").write_text(full, "utf-8")
with ThreadPoolExecutor(2) as ex:
    for name, text in zip(["run1", "run2"], ex.map(lambda n: rc.ask(full, n), ["run1", "run2"])):
        print(name, text.splitlines()[0] if text else "empty")
