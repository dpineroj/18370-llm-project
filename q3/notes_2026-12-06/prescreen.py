"""Pre-screen a new generator on Sonnet 5 (claude -p) before freezing any record.

Usage: prescreen.py topic.slug SEED [SEED ...]

Renders each seed without emitting a draft, sends the text once through claude -p (at most 4
at a time) and grades the reply against both independent solvers. Replies are saved under
logs/prescreen/. Nothing here is a record: a generator that misses is then emitted with a fresh
seed and sent through the normal pipeline (q3 send, batch_hunt.py).
"""

import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location("fh", Path(__file__).with_name("fail_hunt.py"))
fh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fh)

from tools import gen  # noqa: E402


def one(name, seed, prompt, reference):
    reply = fh.recall.ask_sonnet(prompt)
    out = ROOT / "logs" / "prescreen" / f"{name}-{seed}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"generator": name, "seed": seed, "prompt": prompt,
                               "reference": reference, **reply}, indent=1), "utf-8")
    if not reply.get("ok"):
        return seed, reference, None, "error"
    got = fh.final_answer(reply["text"])
    ref = fh.recall.parse_final("Final answer: " + reference.strip("$ "))
    if got is None or not isinstance(ref, float):
        return seed, reference, got, "check by hand"
    return seed, reference, got, "correct" if fh.recall.same(got, ref) else "WRONG"


def main():
    name, seeds = sys.argv[1], [int(s) for s in sys.argv[2:]]
    module = gen.load(fh.PATHS, name)
    # rendering uses Matplotlib's math parser, which is not thread-safe: render serially
    jobs = [(name, s, *gen.evaluate(fh.PATHS, name, module, s)) for s in seeds]
    with ThreadPoolExecutor(4) as pool:
        for seed, ref, got, verdict in pool.map(lambda j: one(*j), jobs):
            print(f"{name} seed {seed}: reference {ref}, reply {got}: {verdict}", flush=True)


if __name__ == "__main__":
    main()
