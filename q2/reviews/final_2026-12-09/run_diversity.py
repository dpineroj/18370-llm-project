"""Official diversity prompt on the 537-pair Q2 set after withdrawing d588 and d626 (2026-12-09).

Same model and settings as the 2026-12-04 final run (gpt-5.4, reasoning_effort high). Reads
build/q2_diversity_input.md from `python -m tools q2 diversity`; the exact input is copied to
diversity.prompt.md. Cached: rerunning reuses diversity.reply.md.
"""

import importlib.util
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "rc", ROOT / "q3/reviews/final_2026-12-09/run_checks.py")
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)
rc.OUT = OUT
text = rc.ask((ROOT / "build/q2_diversity_input.md").read_text("utf-8"), "diversity")
(OUT / "diversity.md").write_text(text, "utf-8")
shutil.copyfile(ROOT / "build/q2_diversity_input.md", OUT / "diversity.input.md")
print(text.splitlines()[0] if text else "empty reply")
