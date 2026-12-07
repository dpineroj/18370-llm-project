"""Probe the 42 selected Q3 bank entries on the thinking-off stand-in (user decision 2026-12-06).

Diagnostic: it estimates which selected entries the baseline misses; it changes no file the
submission is built from. Each question is sent byte-for-byte as it appears in the submission,
3 tries each, in one Message Batch (claude-sonnet-5, thinking disabled, neutral system prompt).
A tool-free Opus judge (claude -p, the 2026-12-03 judge prompt) grades every reply.

  run              needs ANTHROPIC_API_KEY; creates the batch, waits, stores raw results
  collect [ID]     needs the key; stores raw results
  judge   [ID]     no key; claude -p Opus judge, 4 at a time, verdicts cached in logs/
  report  [ID]     no key; writes q3/proof_bank/thinkoff_probe_2026-12-06.md
"""

import importlib.util
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.submission import read_fields  # noqa: E402

spec = importlib.util.spec_from_file_location("sp", Path(__file__).with_name("sonnet_probe.py"))
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)

TAG = "q3bank-thinkoff"
TRIES = 3
MODEL = "claude-sonnet-5"
SYSTEM = "You are a helpful assistant."
REPORT = ROOT / "q3/proof_bank/thinkoff_probe_2026-12-06.md"
REPLIES = ROOT / "q3/proof_bank/thinkoff_replies_2026-12-06"
TITLE = "the 42 selected bank entries"


def entries():
    sel = json.loads((ROOT / "q3/proof_bank/submission_selection.json").read_text("utf-8"))
    bank = (ROOT / "q3/all_q3_questions.md").read_text("utf-8")
    rows = {i: (q, a, t) for i, q, a, t in read_fields(bank, 3)}
    return [(e["bank_id"], e["submission_id"], *rows[e["bank_id"]][:2]) for e in sel["entries"]]


def run():
    import anthropic

    client = anthropic.Anthropic()
    requests = [{"custom_id": f"{bid.replace('-', '')}-t{k}", "params": {
        "model": MODEL, "max_tokens": 32000, "system": SYSTEM, "thinking": {"type": "disabled"},
        "messages": [{"role": "user", "content": q}]}}
        for bid, _sid, q, _a in entries() for k in range(1, TRIES + 1)]
    batch = client.messages.batches.create(requests=requests)
    (ROOT / "logs" / f"{TAG}-{batch.id}.json").write_text(
        json.dumps({"requests": len(requests)}), "utf-8")
    print(f"batch {batch.id}: {len(requests)} requests", flush=True)
    while client.messages.batches.retrieve(batch.id).processing_status != "ended":
        time.sleep(60)
    collect(batch.id, client)


def latest():
    files = [f for f in (ROOT / "logs").glob(f"{TAG}-msgbatch_*.json")]
    return max(files, key=lambda f: f.stat().st_mtime).stem.removeprefix(f"{TAG}-")


def collect(batch_id, client=None):
    import anthropic

    client = client or anthropic.Anthropic()
    raw = ROOT / "logs" / f"{TAG}-{batch_id}-results.jsonl"
    if not raw.exists():
        rows = [{"custom_id": e.custom_id, "result": e.result.to_dict()}
                for e in client.messages.batches.results(batch_id)]
        raw.write_text("".join(json.dumps(r) + "\n" for r in rows), "utf-8")
    print(f"stored {raw.name}; next: thinkoff_probe.py judge {batch_id}")


def replies(batch_id):
    raw = ROOT / "logs" / f"{TAG}-{batch_id}-results.jsonl"
    out = {}
    for line in raw.read_text("utf-8").splitlines():
        o = json.loads(line)
        key, k = o["custom_id"].rsplit("-t", 1)
        r = o["result"]
        text = ""
        if r.get("type") == "succeeded":
            assert all(c.get("type") != "thinking" for c in r["message"]["content"])
            text = "".join(c.get("text", "") for c in r["message"]["content"]
                           if c.get("type") == "text")
        out[(key, int(k))] = text
    return out


def judge(batch_id):
    got = replies(batch_id)
    work = Path(__import__("tempfile").mkdtemp(prefix="q3bank-judge-"))
    jobs = [(bid, k, q, a, got.get((bid.replace("-", ""), k), ""))
            for bid, _sid, q, a in entries() for k in range(1, TRIES + 1)]

    def one(job):
        bid, k, q, a, reply = job
        vfile = ROOT / "logs" / f"{TAG}-{bid}-t{k}-judge.txt"
        if vfile.exists():
            return bid, k, vfile.read_text("utf-8").strip()
        if not reply.strip():
            return bid, k, "NO REPLY"
        _, jo = sp.call(sp.JUDGE, sp.JUDGE_PROMPT.format(q=q, a=a, r=reply), work)
        verdict = (jo.get("result") or "JUDGE FAILED").strip().splitlines()[0]
        if verdict.startswith(("SOLVED", "CHALLENGE")):  # never cache errors or limit notices
            vfile.write_text(verdict + "\n", encoding="utf-8", newline="\n")
        return bid, k, verdict

    with ThreadPoolExecutor(4) as pool:
        for bid, k, verdict in pool.map(one, jobs):
            print(f"{bid} t{k}: {verdict[:110]}", flush=True)
    report(batch_id)


def report(batch_id):
    got = replies(batch_id)
    out_dir = REPLIES
    out_dir.mkdir(exist_ok=True)
    items = entries()
    lines = [f"# Thinking-off probe of {TITLE} (2026-12-06)", "",
             f"Diagnostic; see q3/proof_bank/thinkoff_probe.py. Batch {batch_id}: "
             f"{MODEL}, thinking disabled, {TRIES} tries. Judge: claude-opus-5-5 (claude -p), "
             "tool-free, prompt of 2026-12-03.", "",
             "| Bank | Submission | Challenges | Verdicts |", "|---|---|---|---|"]
    total = 0
    for bid, sid, _q, _a in items:
        verdicts = []
        for k in range(1, TRIES + 1):
            reply = got.get((bid.replace("-", ""), k), "")
            if reply:
                (out_dir / f"{bid}-t{k}.md").write_text(reply + "\n", "utf-8", newline="\n")
            vfile = ROOT / "logs" / f"{TAG}-{bid}-t{k}-judge.txt"
            verdicts.append(vfile.read_text("utf-8").strip() if vfile.exists() else "PENDING")
        hits = sum(v.startswith("CHALLENGE") for v in verdicts)
        total += hits >= min(2, TRIES)
        cell = " / ".join(re.sub(r"\|", "/", v)[:140] for v in verdicts)
        lines.append(f"| {bid} | {sid} | {hits}/{TRIES} | {cell} |")
    need = min(2, TRIES)
    lines += ["", f"Entries challenged on at least {need} of {TRIES} tries: "
                  f"{total} of {len(items)}."]
    REPORT.write_text("\n".join(lines) + "\n", "utf-8", newline="\n")
    print(f"{total} of {len(items)} challenged on >= {min(2, TRIES)} tries; wrote {REPORT.name}")


if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "run":
        run()
    else:
        {"collect": collect, "judge": judge, "report": report}[cmd](rest[0] if rest else latest())
