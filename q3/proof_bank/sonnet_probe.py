# ruff: noqa: E501  (JUDGE_PROMPT is kept verbatim as it was run)
"""Send each selected Q3 bank entry once to the Sonnet stand-in, then judge each reply.

Usage (repo root): python q3/proof_bank/sonnet_probe.py <workdir>
Diagnostic only (user decision 2026-12-03): it estimates how many selected entries the baseline
misses; it does not gate the submission. Each question is sent exactly once, byte-for-byte as it
appears in the submission, from <workdir> (outside the repo) with no tools and a neutral system
prompt. Receipts go to logs/q3bank-<id>-sonnet.json and are never resent. A separate tool-free
Opus judge compares each reply with the reference and must say CHALLENGE only for a clear
error, partial solution or wrong final result. Results: q3/proof_bank/sonnet_probe_2026-12-03.md.
"""

import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.submission import read_fields  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"
BASE = [
    CLAUDE,
    "-p",
    "--tools",
    "",
    "--strict-mcp-config",
    "--no-session-persistence",
    "--output-format",
    "json",
]
SEND = [*BASE, "--model", "sonnet", "--system-prompt", "You are a helpful assistant."]
JUDGE = [*BASE, "--model", "opus"]
JUDGE_PROMPT = """You are grading a single-shot answer to a control-systems question against a verified reference.
The answer CHALLENGES the question only if it contains an incorrect final result, a missing
required part (partial solution), or a substantive error in a required proof step. Notation,
equivalent forms, extra correct detail and minor slips that do not affect any required result
do NOT count. If unsure, answer SOLVED.

QUESTION:
{q}

REFERENCE:
{a}

ANSWER TO GRADE:
{r}

Reply with exactly one line: CHALLENGE: <reason in under 25 words> or SOLVED: <reason in under 25 words>."""


def call(cmd, prompt, work):
    proc = subprocess.run(
        cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=work, timeout=1500
    )
    out = json.loads(proc.stdout) if proc.stdout.strip().startswith("{") else {}
    return proc, out


def run(item, rows, work):
    bid = item["bank_id"]
    q, a, _ = rows[bid]
    receipt = ROOT / "logs" / f"q3bank-{bid}-sonnet.json"
    if receipt.exists():
        rec = json.loads(receipt.read_text(encoding="utf-8"))
    else:
        proc, out = call(SEND, q, work)
        rec = {
            "bank_id": bid,
            "command": SEND,
            "returncode": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr[-2000:],
        }
        if proc.returncode and not proc.stdout.strip():
            # The CLI never started (e.g. mid-run auto-update): no reply exists, nothing sent.
            return bid, item["submission_id"], "LAUNCH FAILED", "", []
        receipt.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    out = json.loads(rec["stdout"]) if rec["stdout"].strip().startswith("{") else {}
    reply = (out.get("result") or "").strip()
    models = sorted((out.get("modelUsage") or {}).keys())
    if not reply:
        return bid, item["submission_id"], "NO REPLY", "", models
    vfile = ROOT / "logs" / f"q3bank-{bid}-judge.txt"
    if vfile.exists():
        verdict = vfile.read_text(encoding="utf-8").strip()
    else:
        _, jo = call(JUDGE, JUDGE_PROMPT.format(q=q, a=a, r=reply), work)
        verdict = (jo.get("result") or "JUDGE FAILED").strip().splitlines()[0]
        if verdict != "JUDGE FAILED":
            vfile.write_text(verdict + "\n", encoding="utf-8", newline="\n")
    return bid, item["submission_id"], verdict, reply, models


def main():
    work = Path(sys.argv[1])
    work.mkdir(parents=True, exist_ok=True)
    sel = json.loads((ROOT / "q3/proof_bank/submission_selection.json").read_text("utf-8"))
    bank = (ROOT / "q3/all_q3_questions.md").read_text("utf-8")
    rows = {i: (q, a, t) for i, q, a, t in read_fields(bank, 3)}
    items, title, report = (
        sel["entries"],
        "the 42 selected bank entries",
        "sonnet_probe_2026-12-03.md",
    )
    if sys.argv[2:] == ["rest"]:
        review = (ROOT / "q3/proof_bank/review_2026-12-03.md").read_text("utf-8")
        drops = set(re.findall(r"^\| (Q3-\d+) \|.*\| drop", review, re.M))
        chosen = {e["bank_id"] for e in items}
        items = [{"bank_id": i, "submission_id": "-"} for i in rows if i not in chosen | drops]
        title, report = f"{len(items)} unselected bank entries", "sonnet_probe_rest_2026-12-03.md"

    def safe(it):
        try:
            return run(it, rows, work)
        except Exception as exc:  # one failure must not stop the batch
            return it["bank_id"], it["submission_id"], f"ERROR {type(exc).__name__}", "", []

    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(safe, items))
    out_dir = ROOT / "q3/proof_bank/sonnet_replies_2026-12-03"
    out_dir.mkdir(exist_ok=True)
    lines = [
        f"# Sonnet stand-in probe of {title} (2026-12-03)",
        "",
        "Diagnostic only; see q3/proof_bank/sonnet_probe.py. Judge: claude-opus-5-5, tool-free.",
        "",
        "| Bank | Submission | Verdict | Model |",
        "|---|---|---|---|",
    ]
    hits = 0
    for bid, sid, verdict, reply, models in results:
        if reply:
            (out_dir / f"{bid}.md").write_text(reply + "\n", encoding="utf-8", newline="\n")
        hits += verdict.startswith("CHALLENGE")
        cell = re.sub(r"\|", "/", verdict)
        lines.append(f"| {bid} | {sid} | {cell} | {', '.join(models)} |")
    lines += ["", f"CHALLENGE: {hits} of {len(results)}"]
    (ROOT / "q3/proof_bank" / report).write_text(
        "\n".join(lines) + "\n", encoding="utf-8", newline="\n"
    )
    print(f"CHALLENGE {hits}/{len(results)}")


if __name__ == "__main__":
    main()
