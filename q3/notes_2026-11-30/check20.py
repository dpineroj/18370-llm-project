"""Run the replay() 20-seed gate (tools.gen.evaluate) on each new generator without emitting."""
import json, random, sys, time
from pathlib import Path
root = Path(sys.argv[1]); sys.path.insert(0, str(root))
from tools import gen
from tools.paths import RepoPaths
names = sys.argv[2:]
paths = RepoPaths(root, "q3")
out = {}
for name in names:
    t = time.time()
    module = gen.load(paths, name)
    assert module.META["target_section"] == "q3"
    trials = random.Random(42).sample(range(1 << 31), 20)
    answers = [gen.evaluate(paths, name, module, s)[1] for s in trials]
    prompt, answer = gen.evaluate(paths, name, module, 42)
    out[name] = {"answer42": answer, "prompt42": prompt, "trials": answers,
                 "distinct": len(set(answers)), "secs": round(time.time() - t, 1)}
    print(f"PASS {name}: 20/20 seeds + seed 42 -> {answer}  ({out[name]['distinct']} distinct answers, {out[name]['secs']}s)", flush=True)
Path(sys.argv[0]).with_name("check20_out.json").write_text(json.dumps(out, indent=1))
