"""Send Q3 drafts to Claude Sonnet 5 until it answers one wrong, and record that reply.

Usage (repo root):
    .venv\\Scripts\\python.exe q3\\notes_2026-12-06\\fail_hunt.py [--tries 5] ITEM [ITEM ...]
ITEM is an existing draft (d150) or topic.slug:seed (emitted, or re-emitted when every earlier
record of the generator is rejected; skipped when one is still open).

User decision 2026-12-06: any wrong Sonnet 5 answer that passes the diversity and
well-formedness checks goes to the Q3 bank. Course staff run the official baseline; this is
the pre-screen. Each send is the frozen prompt build/q3_prompts/dNNN.txt, byte for byte, in a
fresh `claude -p` session (no tools, neutral system prompt, claude-sonnet-5, output cap 128k),
with a receipt logs/q3-dNNN-sonnet5-cli-tK.json kept for every try. The first wrong reply is
recorded with `q3 record` and graded false; if all tries are right the first reply is recorded
and the draft rejected. Notes state the tally and the receipts, so nothing is hidden. Answers
the grader cannot read stop the loop for a manual check. Prints one line per item.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiment-harness"))
from harness import recall  # noqa: E402

from tools import q2, schema  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

PY = sys.executable
MODEL = "claude-sonnet-5"
NAME = "Claude Sonnet 5 (claude -p, no tools, single shot)"
CMD = [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
       "--strict-mcp-config", "--no-session-persistence", "--system-prompt",
       "You are a helpful assistant.",
       "--output-format", "json"]
PATHS = RepoPaths(ROOT, "q3")
TODAY = date.today().isoformat()


def tool(*args):
    p = subprocess.run([PY, "-m", "tools", *args], cwd=ROOT, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"tools {' '.join(args)}: {(p.stdout + p.stderr)[-400:]}")
    return p.stdout


def records(name):
    return [r for r in q2.scan(PATHS).records
            if (r.meta.get("generator") or {}).get("name") == name]


def draft_for(item):
    if re.fullmatch(r"d\d{3}", item):
        return item
    name, _, seed = item.rpartition(":")
    earlier = records(name)
    if any(r.meta["status"] != "rejected" for r in earlier):
        raise RuntimeError(f"{name} has an open record; skipped")
    extra = ["--reemit"] if earlier else []
    return Path(tool("gen", "emit", name, "--seed", seed, *extra).strip().splitlines()[-1]).stem


def final_answer(text):
    """The reply's final number, or None when it cannot be read with confidence."""
    text = text.replace("−", "-")  # Unicode minus sign
    # a unary minus before a LaTeX command ("- \frac{7}{6}") must keep its sign
    text = re.sub(r"(?<![\w)}\]])-\s+(?=\\)", "-", text)
    v = recall.parse_final(text)
    if isinstance(v, float):
        return v
    # an "Answer" heading or bold label: its first bold number, else its boxed value, else
    # its first number (later numbers are usually commentary)
    heads = list(re.finditer(r"(?im)^\s*(?:#+\s*|\*\*)(?:final\s+)?(?:answer|result)\b.*$", text))
    if heads:
        sec = text[heads[-1].start():]
        bold = re.findall(r"\*\*[^*\d-]*(-?\d+(?:\.\d+)?)[^*]*\*\*", sec)
        if bold:
            return float(bold[0])
        box = re.findall(r"\\boxed\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", sec)
        if box:
            v = recall.parse_final("Final answer: " + box[-1].split("=")[-1])
            if isinstance(v, float):
                return v
        nums = re.findall(r"(?<![\w.])(-?\d+(?:\.\d+)?)(?![\w.])", sec)
        if nums:
            return float(nums[0])
    boxed = re.findall(r"\\boxed\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", text)
    if boxed:
        v = recall.parse_final("Final answer: " + boxed[-1].split("=")[-1])
        if isinstance(v, float):
            return v
    tail = [ln for ln in text.strip().splitlines() if ln.strip()][-3:]
    nums = [m for ln in tail for m in re.findall(r"=\s*\$?\s*(-?\d+(?:\.\d+)?)\b", ln)]
    return float(nums[-1]) if nums else None


def send(draft, k, prompt, work, env):
    receipt = ROOT / "logs" / f"q3-{draft}-sonnet5-cli-t{k}.json"
    with receipt.open("x", encoding="utf-8") as f:  # claim first: never a silent resend
        json.dump({"draft": draft, "try": k, "command": CMD, "sent": TODAY}, f)
    p = subprocess.run(CMD, input=prompt, capture_output=True, cwd=work, timeout=1800, env=env)
    text = p.stdout.decode("utf-8", "replace")
    receipt.write_text(json.dumps({"draft": draft, "try": k, "command": CMD, "sent": TODAY,
                                   "returncode": p.returncode, "stdout": text,
                                   "stderr": p.stderr.decode("utf-8", "replace")}), "utf-8")
    out = json.loads(text)
    ok = (not out.get("is_error") and out.get("num_turns") == 1
          and out.get("stop_reason") == "end_turn"
          and list(out.get("modelUsage", {})) == [MODEL] and out.get("result", "").strip())
    if not ok:
        raise RuntimeError(f"try {k} failed check (stop={out.get('stop_reason')})")
    reply = receipt.with_suffix(".md")
    reply.write_text(out["result"], encoding="utf-8")
    return receipt, reply, out["result"], out.get("usage", {}).get("output_tokens")


def finish(draft, reply, wrong, tally, receipts):
    tool("q3", "record", draft, "--response", str(reply), "--model", NAME, "--version", MODEL,
         "--date", TODAY)
    rec = q2._load(PATHS, draft)
    rec.meta["grade"].update(
        correct=not wrong, graded_by="Claude Opus 5.5 (Claude Code)",
        method="automatic comparison of the reply's final number with the verified reference "
               "answer (q3/notes_2026-12-06/fail_hunt.py)")
    if not wrong:
        rec.meta["status"] = "rejected"
    note = (f"Sonnet 5 pre-screen (user decision 2026-12-06): {tally}; recorded reply is "
            f"{reply.stem}. Receipts: {', '.join(r.name for r in receipts)} in logs/.")
    rec.meta["notes"] = (rec.meta.get("notes") or "").rstrip() + (" " if rec.meta.get("notes")
                                                                    else "") + note
    q2._set_section(rec, "Grading", (
        "The recorded reply's final answer differs from the verified reference answer."
        if wrong else "The baseline's final answer agrees with the verified reference answer."))
    path = rec.path
    path.write_text(schema.serialize_entry(rec.meta, rec.entry.body), "utf-8", newline="\n")


def hunt(item, tries, work, env):
    draft = draft_for(item)
    rec = q2._load(PATHS, draft)
    if rec.meta["status"] == "draft":
        tool("q3", "send", draft)
    elif rec.meta["status"] != "sent" or list((ROOT / "logs").glob(f"q3-{draft}-*")):
        return f"{draft}: status {rec.meta['status']} or earlier receipts; skipped"
    ref = float(recall.parse_final("Final answer: " + rec.text("Reference Answer").strip("$ ")))
    prompt = (ROOT / "build" / "q3_prompts" / f"{draft}.txt").read_bytes()
    receipts, answers = [], []
    first = None
    for k in range(1, tries + 1):
        receipt, reply, text, ntok = send(draft, k, prompt, work, env)
        receipts.append(receipt)
        got = final_answer(text)
        answers.append(f"{got:g}" if got is not None else "?")
        first = first or reply
        if got is None:
            return f"{draft}: try {k} unreadable, check {reply.name} by hand ({answers})"
        if not recall.same(got, ref):
            finish(draft, reply, True, f"wrong on try {k} of {k} ({answers}, reference {ref:g})",
                   receipts)
            return f"{draft}: WRONG on try {k}: {answers} vs {ref:g} -> recorded, needs reviews"
    finish(draft, first, False, f"correct on all {tries} tries ({answers})", receipts)
    return f"{draft}: correct {tries}/{tries} -> rejected"


def main(argv):
    tries = 5
    if argv[:1] == ["--tries"]:
        tries, argv = int(argv[1]), argv[2:]
    work = Path(tempfile.mkdtemp(prefix="q3-hunt-"))
    env = {**os.environ, "CLAUDE_CODE_MAX_OUTPUT_TOKENS": "128000"}
    for item in argv:
        try:
            print(hunt(item, tries, work, env), flush=True)
        except Exception as e:  # report and go on to the next item
            print(f"{item}: ERROR {e}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
