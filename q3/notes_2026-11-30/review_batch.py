"""Red-team review and blind solve for Q3 drafts via fresh, tool-free Claude Opus sessions.

Usage (repo root): python q3/notes_2026-11-30/review_batch.py <workdir>
    [--section q2 --out DIR] d102 ...
Writes <out>/{red,blind}_dNNN.md (default q3/reviews/sonnet_baseline_2026-11-30) with the
prompt, response and run metadata. Never resends a review that already exists. At most 4
sessions run at once.
"""

import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(sys.argv[1])
ARGS = sys.argv[2:]
SECTION, OUT = "q3", ROOT / "q3" / "reviews" / "sonnet_baseline_2026-11-30"
while ARGS and ARGS[0].startswith("--"):
    if ARGS[0] == "--section":
        SECTION = ARGS[1]
    elif ARGS[0] == "--out":
        OUT = ROOT / ARGS[1]
    ARGS = ARGS[2:]
OUT.mkdir(parents=True, exist_ok=True)
CMD = [shutil.which("claude") or "claude", "-p", "--model", "opus", "--tools", "",
       "--strict-mcp-config", "--no-session-persistence", "--system-prompt",
       "You are a helpful assistant.", "--output-format", "json"]
RED = ("You are reviewing a question written for an undergraduate control-systems course "
       "project. This question is malformed in at least one way; find it. Check it strictly "
       "against each criterion: (a) it is control-systems content from such a course; (b) it is "
       "completely self-contained, with every parameter, transfer function and convention "
       "given; (c) it has exactly one mathematically correct answer up to stated rounding; "
       "(d) it states clearly what is asked and in what form; (e) it is answerable purely in "
       "text, with no figure, image, link or file. Also check the stated reference answer and "
       "say whether it is correct. For each criterion give PASS or FAIL with concrete "
       "reasoning, then a one-line overall verdict. If you find no real defect after checking, "
       "say so plainly rather than inventing one.")


def section(text, title):
    return re.search(rf"## {title}\n\n(.*?)\n\n## ", text, re.S).group(1).strip()


def run(kind, draft):
    target = OUT / f"{kind}_{draft}.md"
    if target.exists():
        return f"{kind} {draft}: exists"
    rec = (ROOT / SECTION / "items" / f"{draft}.md").read_text(encoding="utf-8")
    question = (ROOT / "build" / f"{SECTION}_prompts" / f"{draft}.txt").read_text(encoding="utf-8")
    if kind == "blind":
        prompt = question
    else:
        prompt = (f"{RED}\n\nQUESTION:\n{question}\n\nREFERENCE ANSWER: "
                  f"{section(rec, 'Reference Answer')}\n")
    WORK.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(CMD, input=prompt.encode("utf-8"), capture_output=True, cwd=WORK,
                          timeout=1800)
    out = json.loads(proc.stdout.decode("utf-8", "replace"))
    models = list(out.get("modelUsage", {}))
    if out.get("is_error") or out.get("num_turns") != 1 or not out.get("result", "").strip():
        return f"{kind} {draft}: FAILED ({out.get('subtype')})"
    title = "Red-team review" if kind == "red" else "Blind second-model solve"
    target.write_text(
        f"# {title}: {SECTION} {draft}\n\nModel: {models[0]} via "
        "`claude -p --model opus --tools \"\" "
        "--strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, "
        "2026-11-30. Same model family as the question author (independent context, not model "
        f"diversity).\n\n## Prompt\n\n````\n{prompt}\n````\n\n## Response\n\n{out['result']}\n",
        encoding="utf-8", newline="\n")
    return f"{kind} {draft}: ok"


jobs = [(k, d) for d in ARGS for k in ("red", "blind")]
with ThreadPoolExecutor(max_workers=4) as pool:
    for line in pool.map(lambda j: run(*j), jobs):
        print(line, flush=True)
