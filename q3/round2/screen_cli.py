"""Adaptive thinking-off screen of a round bank through `claude -p` (no API credit needed).

Usage (repo root): python q3/round2/screen_cli.py [--round roundN] screen [workers] | report

Stand-in: claude-sonnet-5, thinking off (MAX_THINKING_TOKENS=0), neutral system prompt, no tools,
single shot, output cap 32000 tokens; sent through the Claude Code CLI on the plan because the API
credit ran out on 2026-12-07 (user decision: run it here, cost-efficiently).
Each receipt is checked to come from claude-sonnet-5 with no thinking block; otherwise the reply
is not kept.

Cost-saving design (user decision 2026-12-07):
- Tries stop once the outcome is decided: an item qualifies at 2 wrong tries and is dropped as soon
  as 2 wrong of 3 is out of reach. So t2 always follows t1, and t3 is sent only after a 1-1 split.
- Two-stage judge with the 2026-12-03 prompt: claude-sonnet-5 (default thinking, plus a STRICT
  digit-by-digit rule after it missed a last-digit error in testing) grades every reply
  first; only its CHALLENGE verdicts go to claude-opus-5-5, whose verdict is final.
  Calibration 2026-12-07 on 9 round-2 replies with known Opus verdicts (7 wrong, 2 right): the
  plain prompt missed last-digit decimal errors and wrong required parts behind a right final
  line; with STRICT it agreed with Opus on all 9. A reply the
  Sonnet judge calls SOLVED is recorded as solved without an Opus call.
Files (all cached; failed or limit-hit calls are not cached, so a rerun resumes):
  logs/q3r<N>-thinkoff-cli-<ID>-t<k>.json   receipt (model, blocks, usage, prompt, reply)
  logs/q3r<N>-thinkoff-<ID>-t<k>-judge1.txt  Sonnet first-pass verdict
  logs/q3r<N>-thinkoff-<ID>-t<k>-judge.txt   final verdict (Opus, or the Sonnet SOLVED)
"""

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROUND = "round2"
if len(sys.argv) > 2 and sys.argv[1] == "--round":
    ROUND = sys.argv[2]
    del sys.argv[1:3]
R = ROUND.removeprefix("round")
TAG = f"q3r{R}-thinkoff"
# --gate (user decision 2026-12-09, usage saving): stop after a SOLVED t1; send t2/t3 only
# when t1 is wrong. Items stopped this way are recorded as "solved on t1 (gate)".
GATE = "--gate" in sys.argv
if GATE:
    sys.argv.remove("--gate")
MODEL = "claude-sonnet-5"
TRIES = 3
CLAUDE = shutil.which("claude") or "claude"
BASE = [CLAUDE, "-p", "--tools", "", "--strict-mcp-config", "--no-session-persistence"]
SEND = [*BASE, "--model", MODEL, "--system-prompt", "You are a helpful assistant.",
        "--output-format", "stream-json", "--verbose"]
JUDGE1 = [*BASE, "--model", MODEL, "--output-format", "json"]
JUDGE2 = [*BASE, "--model", "claude-opus-5-5", "--output-format", "json"]
LOGS = ROOT / "logs"

spec = importlib.util.spec_from_file_location("sp", ROOT / "q3/proof_bank/sonnet_probe.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)
from tools.submission import read_fields  # noqa: E402  (sonnet_probe puts ROOT on sys.path)


class Stop(Exception):
    """A call failed or hit a limit; stop this item without caching anything."""


def entries():
    bank = (ROOT / f"q3/{ROUND}/questions.md").read_text("utf-8")
    return [(i, q, a) for i, q, a, _t in read_fields(bank, 3)]


def receipt(bid, k):
    return LOGS / f"{TAG}-cli-{bid}-t{k}.json"


def verdict_file(bid, k, stage=""):
    return LOGS / f"{TAG}-{bid}-t{k}-judge{stage}.txt"


def send(bid, k, q, work):
    f = receipt(bid, k)
    if f.exists():
        return json.loads(f.read_text("utf-8"))["reply"]
    env = {**os.environ, "MAX_THINKING_TOKENS": "0", "CLAUDE_CODE_MAX_OUTPUT_TOKENS": "32000"}
    p = subprocess.run(SEND, input=q, capture_output=True, text=True, encoding="utf-8",
                       cwd=work, env=env, timeout=1800)
    models, blocks, result = set(), [], None
    for line in p.stdout.splitlines():
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("type") == "assistant":
            models.add(o["message"].get("model"))
            blocks += [c.get("type") for c in o["message"].get("content", [])]
        elif o.get("type") == "result":
            result = o
    if not result or result.get("is_error") or result.get("subtype") != "success":
        raise Stop(f"send failed: {(result or {}).get('result', p.stderr)[:120]!r}")
    if models != {MODEL} or "thinking" in blocks or "redacted_thinking" in blocks:
        raise Stop(f"reply rejected: models={sorted(models)} blocks={blocks}")
    reply = result.get("result", "")
    f.write_text(json.dumps({"model": MODEL, "thinking": "off (MAX_THINKING_TOKENS=0)",
                             "blocks": blocks, "stop_reason": result.get("stop_reason"),
                             "usage": result.get("usage"), "prompt": q, "reply": reply},
                            ensure_ascii=False, indent=1), "utf-8")
    return reply


STRICT = """
Additional rule for this grading pass: for every decimal value the question asks for at a stated
precision (for example 4 significant figures), take the value the answer finally states and compare
it digit by digit with the reference value rounded to that precision. Any difference in any
required digit, including the last one, is an incorrect final result: say CHALLENGE. Likewise any
missing interval, endpoint, case or count the question asks for is a CHALLENGE.
Grade every part the question explicitly asks for (each lettered part, each requested table, sign
count, limit check, per-interval value or proof), not only the final line. A correct final answer
does not excuse a required part that is wrong or missing: that is a CHALLENGE.
"""


def ask_judge(cmd, q, a, reply, work, strict=False):
    prompt = sp.JUDGE_PROMPT.format(q=q, a=a, r=reply) + (STRICT if strict else "")
    _, out = sp.call(cmd, prompt, work)
    lines = (out.get("result") or "").strip().splitlines()
    verdict = lines[0].strip() if lines else ""
    if out.get("is_error") or not verdict.startswith(("SOLVED", "CHALLENGE")):
        raise Stop(f"judge failed: {verdict[:120]!r}")
    return verdict


def judge(bid, k, q, a, reply, work):
    final = verdict_file(bid, k)
    if final.exists():
        return final.read_text("utf-8").strip()
    if not reply.strip():
        raise Stop("empty reply")
    first = verdict_file(bid, k, "1")
    if not first.exists():
        v1 = ask_judge(JUDGE1, q, a, reply, work, strict=True)
        first.write_text(v1 + "\n", "utf-8", newline="\n")
    v1 = first.read_text("utf-8").strip()
    if v1.startswith("SOLVED"):
        verdict = "SOLVED (Sonnet first pass): " + v1.removeprefix("SOLVED").lstrip(": ")
    else:
        verdict = ask_judge(JUDGE2, q, a, reply, work)
    final.write_text(verdict + "\n", "utf-8", newline="\n")
    return verdict


def screen_item(item, work):
    bid, q, a = item
    wrong = 0
    try:
        for k in range(1, TRIES + 1):
            if wrong >= 2 or wrong + (TRIES - k + 1) < 2 or (GATE and k == 2 and wrong == 0):
                break
            wrong += judge(bid, k, q, a, send(bid, k, q, work), work).startswith("CHALLENGE")
    except Stop as exc:
        return f"{bid}: STOPPED ({exc}); rerun to resume"
    return f"{bid}: {wrong} wrong" + (" -> QUALIFIES" if wrong >= 2 else "")


def screen(workers=2):
    work = Path(tempfile.mkdtemp(prefix=f"q3{ROUND}-cli-screen-"))
    with ThreadPoolExecutor(workers) as pool:
        for line in pool.map(lambda it: screen_item(it, work), entries()):
            print(line, flush=True)
    report()


def report():
    out_dir = ROOT / f"q3/{ROUND}/replies"
    out_dir.mkdir(exist_ok=True)
    lines = [f"# Thinking-off screen of the round-{R} bank (claude -p)", "",
             f"See q3/round2/screen_cli.py. Stand-in {MODEL}, thinking off (MAX_THINKING_TOKENS=0, "
             "receipts checked for no thinking block), up to 3 tries, stopped once decided. Judge: "
             "claude-sonnet-5 first pass; its CHALLENGE verdicts re-judged by claude-opus-5-5 "
             "(final). Prompt of 2026-12-03.", "",
             "| Bank | Wrong | Tries | Verdicts |", "|---|---|---|---|"]
    total = pending = 0
    items = entries()
    for bid, _q, _a in items:
        verdicts = []
        for k in range(1, TRIES + 1):
            f = receipt(bid, k)
            if f.exists():
                reply = json.loads(f.read_text("utf-8"))["reply"]
                (out_dir / f"{bid}-t{k}.md").write_text(reply + "\n", "utf-8", newline="\n")
            v = verdict_file(bid, k)
            if v.exists():
                verdicts.append(v.read_text("utf-8").strip())
        wrong = sum(v.startswith("CHALLENGE") for v in verdicts)
        gated = GATE and len(verdicts) == 1 and wrong == 0
        decided = wrong >= 2 or wrong + (TRIES - len(verdicts)) < 2 or gated
        pending += not decided
        total += wrong >= 2
        cell = " / ".join(re.sub(r"\|", "/", v)[:140] for v in verdicts) or "PENDING"
        note = " (gate: solved on t1)" if gated else "" if decided else " (pending)"
        lines.append(f"| {bid} | {wrong} | {len(verdicts)}{note} "
                     f"| {cell} |")
    lines += ["", f"Qualifying (wrong on >= 2 tries): {total} of {len(items)}; "
                  f"undecided: {pending}."]
    (ROOT / f"q3/{ROUND}/screen_report.md").write_text("\n".join(lines) + "\n", "utf-8",
                                                      newline="\n")
    print(f"{total} of {len(items)} qualify; {pending} undecided")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "screen":
        screen(int(sys.argv[2]) if len(sys.argv) > 2 else 2)
    else:
        report()
