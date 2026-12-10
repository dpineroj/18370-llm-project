"""Review bank entries before they join the Q3 submission (2026-12-06).

For each bank ID, three fresh tool-free claude -p Opus calls (4 IDs at a time):
  red    the section 1.2 rubric of review_question.py ("assume the question is malformed"),
         ending with one line VERDICT: WELL-FORMED or VERDICT: MALFORMED: <reason>
  blind  the question text alone, neutral system prompt
  judge  the 2026-12-03 judge prompt comparing the blind answer with the reference
Outputs: q3/proof_bank/review_2026-12-06/{red,blind,judge}_<ID>.md (cached; reruns skip them).

Usage: review_new.py [--bank FILE --out DIR] Q3-045 Q3-046 ...
(round 2: --bank q3/round2/questions.md --out q3/round2/review R2-001 ...)
"""

import importlib.util
import os
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))
from review_question import RUBRIC  # noqa: E402

from tools.submission import read_fields  # noqa: E402

spec = importlib.util.spec_from_file_location("sp", Path(__file__).with_name("sonnet_probe.py"))
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)

OUT = ROOT / "q3/proof_bank/review_2026-12-06"
BLIND = [*sp.BASE, "--model", "opus", "--system-prompt", "You are a helpful assistant."]
VERDICT = ("\n\nAfter the criteria, end with exactly one line: VERDICT: WELL-FORMED, or "
           "VERDICT: MALFORMED: <the defect in under 30 words>. Only a genuine defect that a "
           "careful grader would accept counts; do not invent one.")


def ask(cmd, prompt, work):
    _, out = sp.call(cmd, prompt, work)
    text = (out.get("result") or "").strip()
    if not text or "hit your" in text.lower() and "limit" in text.lower():
        raise RuntimeError("no reply (limit or launch failure)")
    return text


def review(bid, q, a, work):
    OUT.mkdir(parents=True, exist_ok=True)
    red, blind, judge = (OUT / f"{k}_{bid}.md" for k in ("red", "blind", "judge"))
    if not red.exists():
        red.write_text(ask(sp.JUDGE, f"{RUBRIC}\n\n{bid}\n\n{q}{VERDICT}", work) + "\n", "utf-8")
    if not blind.exists():
        blind.write_text(ask(BLIND, q, work) + "\n", "utf-8")
    if not judge.exists():
        verdict = ask(sp.JUDGE, sp.JUDGE_PROMPT.format(q=q, a=a, r=blind.read_text("utf-8")),
                      work).splitlines()[0]
        judge.write_text(verdict + "\n", "utf-8")
    last = [ln for ln in red.read_text("utf-8").splitlines() if ln.startswith("VERDICT")]
    return bid, (last[-1] if last else "VERDICT: MISSING"), judge.read_text("utf-8").strip()


def main():
    global OUT
    args, bank = sys.argv[1:], ROOT / "q3/all_q3_questions.md"
    while args and args[0] in ("--bank", "--out"):
        if args[0] == "--bank":
            bank = ROOT / args[1]
        else:
            OUT = ROOT / args[1]
        args = args[2:]
    rows = {i: (q, a) for i, q, a, _t in read_fields(bank.read_text("utf-8"), 3)}
    work = Path(tempfile.mkdtemp(prefix="q3bank-review-"))

    def safe(bid):
        try:
            return review(bid, *rows[bid], work)
        except Exception as exc:  # noqa: BLE001 - one failure must not stop the rest
            return bid, f"ERROR {exc}", ""

    with ThreadPoolExecutor(int(os.environ.get("REVIEW_WORKERS", "4"))) as pool:
        for bid, red, judge in pool.map(safe, args):
            blind = "blind agrees" if judge.startswith("SOLVED") else f"BLIND: {judge[:90]}"
            print(f"{bid}: {red[:120]} | {blind}", flush=True)


if __name__ == "__main__":
    main()
