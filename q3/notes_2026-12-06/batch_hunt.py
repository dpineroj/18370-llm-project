"""Q3 fail hunt through the Anthropic Message Batches API (half price), Claude Sonnet 5.

    prepare [--start 3000] [--limit N]   (no key needed) re-emit a fresh seed of every Q3
        generator whose records are all rejected and whose answer is a number, freeze each
        prompt (`q3 send`), and list the drafts in q3/notes_2026-12-06/batch_drafts.txt
    run [--tries 1] [DRAFT ...]          (ANTHROPIC_API_KEY) submit every try of every listed
        draft (default: batch_drafts.txt) as one batch, wait for it, then collect
    collect BATCH_ID                     (ANTHROPIC_API_KEY) fetch a finished batch, store the raw
        results in logs/q3-batch-<id>-results.jsonl, then process them
    process BATCH_ID                     (no key) record a batch from its stored raw results

Same protocol as fail_hunt.py (user decision 2026-12-06): each try is the frozen prompt
build/q3_prompts/dNNN.txt byte for byte as one user message, neutral system prompt, no tools,
claude-sonnet-5, output cap 128k. The manifest logs/q3-batch-<id>.json and one receipt per try
(logs/q3-dNNN-sonnet5-batch-tK.json/.md) are kept. The first wrong try is recorded and graded
false; if every try is right the first is recorded and the draft rejected. Unreadable answers
and failed requests are listed for a manual check and left unrecorded.
"""

import importlib.util
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    "fail_hunt", Path(__file__).with_name("fail_hunt.py"))
fh = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fh)

LIST = Path(__file__).with_name("batch_drafts.txt")
SYSTEM = "You are a helpful assistant."
fh.NAME = "Claude Sonnet 5 (Anthropic Message Batches API, no tools, single shot)"


def numeric_reference(answer):
    """The reference answer as a float when it is one plain number, else None."""
    answer = re.sub(r"^-\s+", "-", answer.strip("$ "))  # "- \frac{7}{6}" keeps its sign
    ref = fh.recall.parse_final("Final answer: " + answer)
    bare = re.sub(r"\\(?:d|t)?frac|\\left|\\right", "", answer)
    if not isinstance(ref, float) or re.search(r"[A-Za-z^,]", bare):
        return None
    return ref


def prepare(start, limit):
    from tools import gen

    by_gen = {}
    for r in fh.q2.scan(fh.PATHS).records:
        g = (r.meta.get("generator") or {}).get("name")
        if g:
            by_gen.setdefault(g, []).append(r)
    drafts = []
    for name, recs in sorted(by_gen.items()):
        if len(drafts) >= limit or any(r.meta["status"] != "rejected" for r in recs):
            continue
        module = gen.load(fh.PATHS, name)
        if module.META.get("target_section") != "q3":
            continue
        used = {r.meta["generator"].get("seed") for r in recs}
        for seed in range(start, start + 20):
            if seed in used:
                continue
            try:
                text, answer = gen.evaluate(fh.PATHS, name, module, seed)
            except (ValueError, AssertionError):
                continue
            if numeric_reference(answer) is None:
                break  # not one plain number: keep the sweep automatically graded
            if any(" ".join(text.split()) == " ".join(r.text("Question").split()) for r in recs):
                print(f"{name}: question text ignores the seed; skipped")
                break
            try:
                d = Path(fh.tool("gen", "emit", name, "--seed", str(seed), "--reemit")
                         .strip().splitlines()[-1]).stem
                fh.tool("q3", "send", d)
            except RuntimeError as e:
                print(f"{name}: {str(e)[-160:]}")
                break
            drafts.append(d)
            print(f"{d}: {name} seed {seed}", flush=True)
            break
    LIST.write_text("\n".join(drafts) + "\n", "utf-8")
    print(f"{len(drafts)} drafts frozen; listed in {LIST.relative_to(ROOT)}")


def run(drafts, tries):
    import anthropic

    client = anthropic.Anthropic()
    requests, skipped = [], []
    for d in drafts:
        rec = fh.q2._load(fh.PATHS, d)
        if rec.meta["status"] != "sent" or list((ROOT / "logs").glob(f"q3-{d}-*")):
            skipped.append(d)
            continue
        prompt = (ROOT / "build" / "q3_prompts" / f"{d}.txt").read_bytes().decode("utf-8")
        for k in range(1, tries + 1):
            requests.append({"custom_id": f"{d}-t{k}", "params": {
                "model": fh.MODEL, "max_tokens": 128000, "system": SYSTEM,
                "messages": [{"role": "user", "content": prompt}]}})
    if skipped:
        print(f"skipped (not sent, or already tried): {' '.join(skipped)}")
    if not requests:
        print("nothing to send")
        return
    stamp = time.strftime("%Y%m%d-%H%M%S")
    claim = ROOT / "logs" / f"q3-batch-pending-{stamp}.json"
    claim.write_text(json.dumps({"requests": requests}), "utf-8")  # claimed before sending
    for d in {r["custom_id"].rsplit("-t", 1)[0] for r in requests}:
        (ROOT / "logs" / f"q3-{d}-sonnet5-batch-claim.json").write_text(
            json.dumps({"draft": d, "manifest": claim.name}), "utf-8")
    batch = client.messages.batches.create(requests=requests)
    manifest = ROOT / "logs" / f"q3-batch-{batch.id}.json"
    claim.rename(manifest)
    print(f"batch {batch.id}: {len(requests)} requests; manifest {manifest.name}", flush=True)
    while client.messages.batches.retrieve(batch.id).processing_status != "ended":
        time.sleep(60)
    collect(batch.id, client)


class _Obj(dict):
    """A stored batch result read back with attribute access (as the SDK objects give)."""

    def __getattr__(self, key):
        v = self.get(key)
        if isinstance(v, dict):
            return _Obj(v)
        if isinstance(v, list):
            return [_Obj(x) if isinstance(x, dict) else x for x in v]
        return v

    def to_dict(self):
        return dict(self)


def collect(batch_id, client=None):
    """Fetch a finished batch, store its raw results, then process them."""
    import anthropic

    client = client or anthropic.Anthropic()
    raw = ROOT / "logs" / f"q3-batch-{batch_id}-results.jsonl"
    if not raw.exists():
        rows = [{"custom_id": e.custom_id, "result": e.result.to_dict()}
                for e in client.messages.batches.results(batch_id)]
        raw.write_text("".join(json.dumps(r) + "\n" for r in rows), "utf-8")
    process(batch_id)


def process(batch_id):
    """Record a batch from its stored raw results (no API key needed)."""
    raw = ROOT / "logs" / f"q3-batch-{batch_id}-results.jsonl"
    tries = {}
    for line in raw.read_text("utf-8").splitlines():
        row = json.loads(line)
        d, k = row["custom_id"].rsplit("-t", 1)
        tries.setdefault(d, {})[int(k)] = _Obj(custom_id=row["custom_id"],
                                                result=_Obj(row["result"]))
    manual = []
    for d in sorted(tries):
        rec = fh.q2._load(fh.PATHS, d)
        if rec.meta["status"] != "sent":
            print(f"{d}: status {rec.meta['status']}, already handled")
            continue
        ref = numeric_reference(rec.text("Reference Answer"))  # None: replies go to a hand check
        receipts, answers, first, wrong = [], [], None, None
        for k in sorted(tries[d]):
            e = tries[d][k]
            receipt = ROOT / "logs" / f"q3-{d}-sonnet5-batch-t{k}.json"
            receipt.write_text(json.dumps({"draft": d, "try": k, "batch": batch_id,
                                           "result": e.result.to_dict()}), "utf-8")
            receipts.append(receipt)
            msg = getattr(e.result, "message", None)
            if e.result.type != "succeeded" or msg.stop_reason != "end_turn":
                answers.append("error")
                continue
            text = "".join(b.text for b in msg.content if getattr(b, "type", None) == "text")
            reply = receipt.with_suffix(".md")
            reply.write_text(text, "utf-8")
            got = fh.final_answer(text) if ref is not None else None
            answers.append(f"{got:g}" if got is not None else "?")
            first = first or reply
            if got is not None and not fh.recall.same(got, ref) and wrong is None:
                wrong = (k, reply)
        n = len(answers)
        if wrong:
            k, reply = wrong
            fh.finish(d, reply, True, f"wrong on try {k} of {n} ({answers}, reference {ref:g})",
                      receipts)
            print(f"{d}: WRONG {answers} vs {ref:g} -> recorded, needs reviews")
        elif "?" in answers or "error" in answers or first is None:
            manual.append(d)
            print(f"{d}: {answers} vs {ref} -> check by hand, not recorded")
        else:
            fh.finish(d, first, False, f"correct on all {n} tries ({answers})", receipts)
            print(f"{d}: correct {answers} -> rejected")
    if manual:
        print(f"manual check: {' '.join(manual)}")


def main(argv):
    cmd, rest = argv[0], argv[1:]
    opts = {}
    while rest and rest[0].startswith("--"):
        opts[rest[0][2:]], rest = int(rest[1]), rest[2:]
    if cmd == "prepare":
        prepare(opts.get("start", 3000), opts.get("limit", 1000))
    elif cmd == "run":
        drafts = rest or LIST.read_text("utf-8").split()
        run(drafts, opts.get("tries", 1))
    elif cmd in ("collect", "process"):
        if rest:
            batch_id = rest[0]
        else:  # the most recent batch manifest in logs/
            latest = max((ROOT / "logs").glob("q3-batch-msgbatch_*[!s].json"),
                         key=lambda f: f.stat().st_mtime)
            batch_id = latest.stem.removeprefix("q3-batch-")
        print(f"batch {batch_id}")
        (collect if cmd == "collect" else process)(batch_id)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
