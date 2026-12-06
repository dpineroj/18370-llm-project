"""Sweep every non-accepted Q3 generator on Sonnet 5 with thinking OFF (user decision 2026-12-06).

Diagnostic only: no record changes. One question per generator: the frozen prompt of its latest
record when it has records (all rejected), else the text rendered at seed 11. Two tries each in
one Message Batch with thinking {"type": "disabled"}. Hits are then confirmed through the record
pipeline (fresh seed or the existing record, 3 tries).

  prepare            no key; writes logs/q3-thinkoff-sweep-items.json
  run                needs ANTHROPIC_API_KEY; creates the batch, waits, collects
  collect [BATCH_ID] needs the key; stores raw results, then reports
  report  [BATCH_ID] no key; grades the stored results
"""

import importlib.util
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("bh", Path(__file__).with_name("batch_hunt.py"))
bh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bh)
fh = bh.fh

TAG = "q3-thinkoff-sweep"
ITEMS = ROOT / "logs" / f"{TAG}-items.json"
TRIES = 2
SEED = 11


def prepare():
    import runpy

    from tools import gen

    by_gen = {}
    for r in fh.q2.scan(fh.PATHS).records:
        g = (r.meta.get("generator") or {}).get("name")
        if g:
            by_gen.setdefault(g, []).append(r)
    items, skipped = [], []
    for f in sorted((ROOT / "generators").rglob("*.py")):
        if f.name.startswith("_"):
            continue
        name = f"{f.parent.name}.{f.stem}"
        try:
            meta = runpy.run_path(str(f)).get("META", {})
        except Exception:  # noqa: BLE001 - a broken generator is simply not swept
            continue
        if meta.get("target_section") != "q3":
            continue
        recs = sorted(by_gen.get(name, []), key=lambda r: r.path.stem)
        if any(r.meta["status"] == "accepted" for r in recs):
            continue
        if recs:
            if any(r.meta["status"] != "rejected" for r in recs):
                skipped.append(f"{name} (open record)")
                continue
            last = recs[-1]
            frozen = ROOT / "build/q3_prompts" / f"{last.path.stem}.txt"
            prompt = (frozen.read_bytes().decode("utf-8") if frozen.exists()
                      else last.text("Question"))
            items.append({"generator": name, "source": last.path.stem, "prompt": prompt,
                          "reference": last.text("Reference Answer").strip()})
        else:
            try:
                prompt, ref = gen.evaluate(fh.PATHS, name, gen.load(fh.PATHS, name), SEED)
            except Exception as e:  # noqa: BLE001
                skipped.append(f"{name} (render failed: {e})")
                continue
            items.append({"generator": name, "source": f"seed {SEED}", "prompt": prompt,
                          "reference": ref})
    ITEMS.write_text(json.dumps(items, indent=1), "utf-8")
    print(f"{len(items)} generators listed in {ITEMS.name}")
    for s in skipped:
        print("skipped:", s)


def run():
    import anthropic

    client = anthropic.Anthropic()
    items = json.loads(ITEMS.read_text("utf-8"))
    requests = [{"custom_id": f"g{i:03d}-t{k}", "params": {
        "model": fh.MODEL, "max_tokens": 32000, "system": bh.SYSTEM,
        "thinking": {"type": "disabled"},
        "messages": [{"role": "user", "content": it["prompt"]}]}}
        for i, it in enumerate(items) for k in range(1, TRIES + 1)]
    batch = client.messages.batches.create(requests=requests)
    (ROOT / "logs" / f"{TAG}-{batch.id}.json").write_text(json.dumps(
        {"items": ITEMS.name, "requests": len(requests)}), "utf-8")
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


def grade(text, reference):
    """'c', 'W' or '?' (hand check)."""
    ref = reference.strip().strip("$ ").lower()
    if ref in ("true", "false"):
        tail = " ".join(text.strip().splitlines()[-6:]).lower()
        found = re.findall(r"\b(true|false)\b", tail)
        if not found:
            return "?"
        return "c" if found[-1] == ref else "W"
    value = bh.numeric_reference(reference)
    got = fh.final_answer(text)
    if value is None or got is None:
        return "?"
    return "c" if fh.recall.same(got, value) else "W"


def report(batch_id):
    items = json.loads(ITEMS.read_text("utf-8"))
    raw = ROOT / "logs" / f"{TAG}-{batch_id}-results.jsonl"
    out = ROOT / "logs" / "prescreen" / "sweep"
    out.mkdir(parents=True, exist_ok=True)
    marks = {}
    for line in raw.read_text("utf-8").splitlines():
        o = json.loads(line)
        gid, k = o["custom_id"].rsplit("-t", 1)
        it = items[int(gid[1:])]
        r = o["result"]
        if r.get("type") != "succeeded":
            marks.setdefault(gid, {})[k] = "E"
            continue
        text = "".join(c.get("text", "") for c in r["message"]["content"]
                       if c.get("type") == "text")
        (out / f"{it['generator']}-t{k}.md").write_text(text, "utf-8")
        marks.setdefault(gid, {})[k] = grade(text, it["reference"])
    hits, hand = [], []
    for gid, m in sorted(marks.items()):
        it = items[int(gid[1:])]
        row = "".join(m[k] for k in sorted(m))
        line = f"{row}  {it['generator']} ({it['source']}) ref {it['reference'][:60]}"
        if "W" in row:
            hits.append(line)
        elif "?" in row or "E" in row:
            hand.append(line)
    print(f"{len(marks)} generators; {len(hits)} with a wrong try; {len(hand)} to check by hand")
    print("\nwrong on at least one try:")
    print("\n".join(hits))
    print("\nhand check:")
    print("\n".join(hand))


if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "prepare":
        prepare()
    elif cmd == "run":
        run()
    else:
        {"collect": collect, "report": report}[cmd](rest[0] if rest else latest())
