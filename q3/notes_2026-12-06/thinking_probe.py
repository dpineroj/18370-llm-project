"""Experiment: how often Sonnet 5 misses with extended thinking switched off.

Diagnostic only: no Q3 record changes. Sends the frozen prompts of the 11 pipeline misses and
of 11 control drafts that Sonnet 5 solved on every try (thinking on), 3 tries each, through one
Message Batch with thinking {"type": "disabled"}.

  run       needs ANTHROPIC_API_KEY; creates the batch, waits, then collects
  collect   [BATCH_ID] needs the key; stores raw results, then reports
  report    [BATCH_ID] no key needed; reads the stored results
"""

import importlib.util
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("bh", Path(__file__).with_name("batch_hunt.py"))
bh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bh)
fh = bh.fh

MISSES = "d105 d154 d155 d138 d163 d180 d263 d270 d277 d281 d327".split()
TRIES = 3
TAG = "q3-thinkoff"


def controls():
    """The first 11 round-3 drafts that were rejected with a single-number reference."""
    names = (ROOT / "q3/notes_2026-12-06/batch_drafts.txt").read_text("utf-8").split()
    out = []
    for d in names:
        rec = fh.q2._load(fh.PATHS, d)
        if rec.meta["status"] == "rejected" and bh.numeric_reference(
                rec.text("Reference Answer")) is not None and d not in ("d302", "d304"):
            out.append(d)
    return out[:11]


def run():
    import anthropic

    client = anthropic.Anthropic()
    requests = []
    for d in MISSES + controls():
        prompt = (ROOT / "build" / "q3_prompts" / f"{d}.txt").read_bytes().decode("utf-8")
        for k in range(1, TRIES + 1):
            requests.append({"custom_id": f"{d}-t{k}", "params": {
                "model": fh.MODEL, "max_tokens": 32000, "system": bh.SYSTEM,
                "thinking": {"type": "disabled"},
                "messages": [{"role": "user", "content": prompt}]}})
    batch = client.messages.batches.create(requests=requests)
    manifest = ROOT / "logs" / f"{TAG}-{batch.id}.json"
    manifest.write_text(json.dumps({"requests": requests}), "utf-8")
    print(f"batch {batch.id}: {len(requests)} requests", flush=True)
    while client.messages.batches.retrieve(batch.id).processing_status != "ended":
        time.sleep(60)
    collect(batch.id, client)


def latest():
    files = sorted((ROOT / "logs").glob(f"{TAG}-msgbatch_*[!s].json"),
                   key=lambda f: f.stat().st_mtime)
    return files[-1].stem.removeprefix(f"{TAG}-")


def collect(batch_id, client=None):
    import anthropic

    client = client or anthropic.Anthropic()
    raw = ROOT / "logs" / f"{TAG}-{batch_id}-results.jsonl"
    if not raw.exists():
        rows = [{"custom_id": e.custom_id, "result": e.result.to_dict()}
                for e in client.messages.batches.results(batch_id)]
        raw.write_text("".join(json.dumps(r) + "\n" for r in rows), "utf-8")
    report(batch_id)


def report(batch_id):
    raw = ROOT / "logs" / f"{TAG}-{batch_id}-results.jsonl"
    res = {}
    for line in raw.read_text("utf-8").splitlines():
        o = json.loads(line)
        d, k = o["custom_id"].rsplit("-t", 1)
        r = o["result"]
        if r.get("type") != "succeeded":
            res.setdefault(d, []).append("E")
            print(f"{o['custom_id']}: {r.get('type')} {json.dumps(r.get('error'))[:200]}")
            continue
        text = "".join(c.get("text", "") for c in r["message"]["content"]
                       if c.get("type") == "text")
        (ROOT / "logs" / "prescreen" / f"thinkoff-{d}-t{k}.md").write_text(text, "utf-8")
        ref = bh.numeric_reference(fh.q2._load(fh.PATHS, d).text("Reference Answer"))
        got = fh.final_answer(text)
        res.setdefault(d, []).append(
            "?" if got is None or ref is None else ("W" if not fh.recall.same(got, ref) else "c"))
    for group, names in (("pipeline misses", MISSES), ("controls", controls())):
        wrong = sum(v.count("W") for d, v in res.items() if d in names)
        total = sum(len(v) for d, v in res.items() if d in names)
        print(f"\n{group}: {wrong}/{total} wrong")
        for d in names:
            print(f"  {d} {''.join(res.get(d, []))}")


if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    (ROOT / "logs" / "prescreen").mkdir(parents=True, exist_ok=True)
    if cmd == "run":
        run()
    else:
        {"collect": collect, "report": report}[cmd](rest[0] if rest else latest())
