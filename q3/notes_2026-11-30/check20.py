"""Run the replay() 20-seed gate (tools.gen.evaluate) on generators without emitting them.

Usage: python check20.py <repo_root> topic.slug [topic.slug ...]
Uses each generator's own target_section. Prints one PASS line per generator; any failure
raises with the tooling's message.
"""

import json
import random
import sys
import time
from pathlib import Path

root = Path(sys.argv[1])
sys.path.insert(0, str(root))
from tools import gen  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

out = {}
for name in sys.argv[2:]:
    start = time.time()
    module = gen.load(RepoPaths(root, "q3"), name)
    paths = RepoPaths(root, module.META["target_section"])
    trials = random.Random(42).sample(range(1 << 31), 20)
    answers = [gen.evaluate(paths, name, module, s)[1] for s in trials]
    prompt, answer = gen.evaluate(paths, name, module, 42)
    out[name] = {"answer42": answer, "prompt42": prompt, "trials": answers,
                 "distinct": len(set(answers)), "secs": round(time.time() - start, 1)}
    print(f"PASS {name}: 20/20 seeds + seed 42 -> {answer}  "
          f"({out[name]['distinct']} distinct answers, {out[name]['secs']}s)", flush=True)
Path(__file__).with_name("check20_out.json").write_text(json.dumps(out, indent=1))
