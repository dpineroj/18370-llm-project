"""Confirm Q3 candidates on the thinking-off stand-in (user decision 2026-12-06), 3 tries each.

  run DRAFT...               needs ANTHROPIC_API_KEY; one Message Batch, thinking disabled,
                             3 tries per frozen prompt; stores receipts, then reports
  collect [BATCH_ID]         needs the key; stores raw results and receipts, then reports
  report  [BATCH_ID]         no key; automatic grades (the reader can misread: check by eye)
  apply BATCH_ID DRAFT MARKS no key; MARKS are the by-eye grades, e.g. WWc. With >= 2 W the
                             record is re-graded wrong (the previous reply is archived, the
                             status set back to sent, the first wrong reply recorded); with
                             fewer, a note is added and a rejected record stays rejected.

Receipts: logs/q3-dNNN-sonnet5-thinkoff-tK.json (raw result) and .md (reply text).
"""

import importlib.util
import json
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("bh", Path(__file__).with_name("batch_hunt.py"))
bh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bh)
fh = bh.fh

TAG = "q3-regrade"
TRIES = 3
NAME = "Claude Sonnet 5 (Anthropic Message Batches API, thinking disabled, no tools, single shot)"


def run(drafts):
    import anthropic

    client = anthropic.Anthropic()
    requests = []
    for d in drafts:
        prompt = (ROOT / "build" / "q3_prompts" / f"{d}.txt").read_bytes().decode("utf-8")
        for k in range(1, TRIES + 1):
            requests.append({"custom_id": f"{d}-t{k}", "params": {
                "model": fh.MODEL, "max_tokens": 32000, "system": bh.SYSTEM,
                "thinking": {"type": "disabled"},
                "messages": [{"role": "user", "content": prompt}]}})
    batch = client.messages.batches.create(requests=requests)
    (ROOT / "logs" / f"{TAG}-{batch.id}.json").write_text(
        json.dumps({"drafts": drafts, "requests": requests}), "utf-8")
    print(f"batch {batch.id}: {len(requests)} requests", flush=True)
    while client.messages.batches.retrieve(batch.id).processing_status != "ended":
        time.sleep(60)
    collect(batch.id, client)


def latest():
    files = [f for f in (ROOT / "logs").glob(f"{TAG}-msgbatch_*.json")
             if not f.name.endswith("-results.json")]
    return max(files, key=lambda f: f.stat().st_mtime).stem.removeprefix(f"{TAG}-")


def collect(batch_id, client=None):
    import anthropic

    client = client or anthropic.Anthropic()
    raw = ROOT / "logs" / f"{TAG}-{batch_id}-results.jsonl"
    if not raw.exists():
        rows = [{"custom_id": e.custom_id, "result": e.result.to_dict()}
                for e in client.messages.batches.results(batch_id)]
        raw.write_text("".join(json.dumps(r) + "\n" for r in rows), "utf-8")
    report(batch_id)


def _results(batch_id):
    raw = ROOT / "logs" / f"{TAG}-{batch_id}-results.jsonl"
    out = {}
    for line in raw.read_text("utf-8").splitlines():
        o = json.loads(line)
        d, k = o["custom_id"].rsplit("-t", 1)
        out.setdefault(d, {})[int(k)] = o["result"]
    return out


def report(batch_id):
    for d, tries in sorted(_results(batch_id).items()):
        marks = []
        for k, r in sorted(tries.items()):
            base = ROOT / "logs" / f"q3-{d}-sonnet5-thinkoff-t{k}"
            base.with_suffix(".json").write_text(json.dumps(r), "utf-8")
            if r.get("type") != "succeeded":
                marks.append("E")
                continue
            msg = r["message"]
            assert all(c.get("type") != "thinking" for c in msg["content"]), "thinking was on"
            text = "".join(c.get("text", "") for c in msg["content"] if c.get("type") == "text")
            base.with_suffix(".md").write_text(text, "utf-8")
            ref = bh.numeric_reference(fh.q2._load(fh.PATHS, d).text("Reference Answer"))
            got = fh.final_answer(text)
            marks.append("?" if got is None or ref is None
                         else ("W" if not fh.recall.same(got, ref) else "c"))
        print(f"{d} {''.join(marks)}")


def apply(batch_id, draft, marks):
    tries = _results(batch_id)[draft]
    assert len(marks) == len(tries) and set(marks) <= {"W", "c"}, "give one W/c per try"
    receipts = [ROOT / "logs" / f"q3-{draft}-sonnet5-thinkoff-t{k}.json" for k in sorted(tries)]
    replies = [r.with_suffix(".md") for r in receipts]
    tally = (f"thinking-off stand-in, batch {batch_id}: {marks.count('W')} of {len(marks)} "
             f"tries wrong ({marks})")
    rec = fh.q2._load(fh.PATHS, draft)
    if marks.count("W") < 2:
        rec.meta["notes"] = (rec.meta.get("notes") or "").rstrip() + (
            f" Thinking-off re-check (user decision 2026-12-06): {tally}; not qualified.")
        rec.path.write_text(fh.schema.serialize_entry(rec.meta, rec.entry.body), "utf-8",
                            newline="\n")
        print(f"{draft}: {tally}; note added, status {rec.meta['status']}")
        return
    old = ROOT / "q3" / "raw" / f"{draft}.md"
    if old.exists():
        shutil.copyfile(old, ROOT / "logs" / f"q3-{draft}-previous-raw.md")
    rec.meta["status"] = "sent"
    rec.path.write_text(fh.schema.serialize_entry(rec.meta, rec.entry.body), "utf-8",
                        newline="\n")
    fh.NAME = NAME
    first_wrong = replies[marks.index("W")]
    fh.finish(draft, first_wrong, True,
              tally + (f"; the earlier thinking-on reply is archived as "
                       f"logs/q3-{draft}-previous-raw.md" if old.exists() else ""), receipts)
    print(f"{draft}: {tally}; re-graded wrong, recorded {first_wrong.name}; needs reviews")


if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "run":  # no drafts given: read them from regrade_drafts.txt
        run(rest or (Path(__file__).with_name("regrade_drafts.txt")).read_text("utf-8").split())
    elif cmd == "apply":
        apply(*rest)
    else:
        {"collect": collect, "report": report}[cmd](rest[0] if rest else latest())
