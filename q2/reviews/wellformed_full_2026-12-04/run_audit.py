"""Full-set well-formedness audit of the accepted Q2 set (2026-12-04).

Usage (repo root): python q2/reviews/wellformed_full_2026-12-04/run_audit.py <workdir> [workers]
Sends batches of 40 accepted questions (with their graded answers) to fresh, tool-free Claude
Opus sessions framed as "each question is malformed in at least one way", and saves each
prompt and reply next to this script. Batches already saved are not resent. Flags are leads
only: each one is checked by hand and given a verdict in verdicts.md.
"""

import json
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from tools import q2  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

OUT = Path(__file__).resolve().parent
WORK = Path(sys.argv[1])
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 3
BATCH = 40
CMD = [shutil.which("claude") or "claude", "-p", "--model", "opus", "--tools", "",
       "--strict-mcp-config", "--no-session-persistence", "--system-prompt",
       "You are a helpful assistant.", "--output-format", "json"]

HEAD = """You are auditing questions written for an undergraduate control-systems course project. \
Each question below is malformed in at least one way under these criteria; find the defect:
(a) it is control-systems content from such a course;
(b) it is completely self-contained, with every parameter, transfer function and convention given;
(c) it has exactly one mathematically correct answer up to stated rounding (no competing readings);
(d) it states clearly what is asked and in what form;
(e) it is answerable purely in text, with no figure, image, link or file.
Each question is followed by the answer that was graded correct. Also say if that answer is wrong.

Reply with exactly one line per question, in order, in this form:
<ID>: NONE
or
<ID>: <criterion letter(s) or WRONG-ANSWER> - <the concrete defect in one sentence>
If after checking you find no real defect, write NONE; do not invent one. No other text.

"""


def run(idx, recs):
    reply_path = OUT / f"batch_{idx:02d}_reply.md"
    if reply_path.exists():
        return idx, "skipped"
    body = "\n\n".join(
        f"=== {r.meta['submission_id']} ===\nQUESTION:\n{r.text('Question')}\n\n"
        f"GRADED ANSWER:\n{r.text('Model Answer')}"
        for r in recs
    )
    prompt = HEAD + body + "\n"
    (OUT / f"batch_{idx:02d}_prompt.md").write_text(prompt, encoding="utf-8", newline="\n")
    wd = WORK / f"b{idx:02d}"
    wd.mkdir(parents=True, exist_ok=True)
    for attempt in (1, 2):
        try:
            proc = subprocess.run(CMD, input=prompt.encode("utf-8"), capture_output=True,
                                  cwd=wd, timeout=1800)
            out = json.loads(proc.stdout.decode("utf-8", "replace"))
            if out.get("is_error"):
                raise RuntimeError(out.get("subtype"))
            break
        except Exception as exc:  # retry once on a stall or error
            if attempt == 2:
                return idx, f"FAILED: {exc}"
    reply_path.write_text(
        f"model: {list(out.get('modelUsage', {'?': 0}))[0]}\n"
        f"ids: {recs[0].meta['submission_id']}..{recs[-1].meta['submission_id']}\n\n"
        + out["result"] + "\n",
        encoding="utf-8", newline="\n")
    return idx, "ok"


paths = RepoPaths(ROOT, "q2")
accepted = q2.scan(paths).accepted()
batches = [accepted[i:i + BATCH] for i in range(0, len(accepted), BATCH)]
print(f"{len(accepted)} accepted, {len(batches)} batches", flush=True)
with ThreadPoolExecutor(WORKERS) as pool:
    for idx, status in pool.map(lambda a: run(*a), enumerate(batches, 1)):
        print(f"batch {idx:02d}: {status}", flush=True)
