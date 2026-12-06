"""Generator sweep: search a generator's seeds for questions the baselines get wrong.

The riddle loop (loop.py) varies wording around a fixed Q2 question. Today's screens showed the
baselines fail on long bookkeeping (Nyquist crossing counts, signed encirclements), not on
wording, and only some instances of a question type. So this loop varies the instance instead:
every seed of a repo generator (generators/<topic>/<slug>.py) renders a fresh question whose
answer two independent solvers agree on (tools.gen.evaluate), and the baselines answer it in
fresh single-prompt sessions.

    python -m harness sweep-screen  --run-id ID --generator topic.slug [...] [--count 5]
                                    [--start 1000] [--sol 2] [--sonnet 2]
    python -m harness sweep-confirm --run-id ID --from SCREEN_ID [--n 10] [--min-wrong 1]
    python -m harness sweep-report  --run-id ID

A seed that draws a wrong answer in the screen is a candidate; sweep-confirm resends its exact
text (re-rendered from the generator and hash-checked) n more times per model. To make one a
Q3 draft: `python -m tools gen emit topic.slug --seed N`, then the usual single-shot baseline
send. These repeats are diagnostic trials, separate from that one-shot course result.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from harness import recall
from harness.config import REPO_ROOT
from harness.store import now

WHO = ("sol", "sonnet")


def _tools():
    if str(REPO_ROOT) not in sys.path:
        sys.path.insert(0, str(REPO_ROOT))
    from tools import gen
    from tools.paths import RepoPaths
    return gen, RepoPaths


def reference(answer: str) -> float | str:
    """A generator's reference answer as a number, or a lower-case word (true/false/choice)."""
    text = answer.strip().strip("$").strip()
    if re.fullmatch(r"[A-Za-z]+", text):
        return text.lower()
    val = recall.parse_final("Final answer: " + text)
    if not isinstance(val, float):
        raise ValueError(f"unsupported reference answer {answer!r}")
    return val


def grade(ref: float | str, text: str) -> tuple[str, float | str | None]:
    if isinstance(ref, str):
        lines = [ln for ln in text.splitlines() if "final answer" in ln.lower()]
        if not lines:
            return "no_answer", None
        words = re.findall(r"[a-z]+", lines[-1].split(":", 1)[-1].lower())
        final = next((w for w in words if w in ("true", "false", "yes", "no") or w == ref), None)
        return ("no_answer" if final is None else "correct" if final == ref else "wrong"), final
    final = recall.parse_final(text)
    if final is None:
        return "no_answer", None
    return ("correct" if recall.same(final, ref) else "wrong"), final


def used_seeds(name: str) -> set[int]:
    """Seeds of this generator already in a Q2/Q3 record (not fresh)."""
    out = set()
    for p in list(REPO_ROOT.glob("q2/items/d*.md")) + list(REPO_ROOT.glob("q3/items/d*.md")):
        t = p.read_text("utf-8")
        if f"name: {name}" in t:
            m = re.search(r"^\s+seed:\s*(\d+)", t, re.M)
            if m:
                out.add(int(m.group(1)))
    return out


def render(name: str, seed: int) -> tuple[str, str]:
    gen, RepoPaths = _tools()
    module = gen.load(RepoPaths(REPO_ROOT, "q3"), name)
    section = module.META["target_section"]
    return gen.evaluate(RepoPaths(REPO_ROOT, section), name, module, seed)


def instance(name: str, seed: int) -> dict:
    """One rendered question; ValueError if the seed is inadmissible or the answer unsupported."""
    prompt, ans = render(name, seed)
    return {"iid": f"{name.split('.')[-1]}-s{seed}", "generator": name, "seed": seed,
            "question": prompt, "reference": ans, "ref": reference(ans),
            "sha256": hashlib.sha256(prompt.encode()).hexdigest()}


def instances(name: str, count: int, start: int, max_tries: int = 200) -> list[dict]:
    skip, out, seed = used_seeds(name), [], start
    while len(out) < count and seed < start + max_tries:
        if seed not in skip:
            try:
                out.append(instance(name, seed))
            except ValueError:
                pass  # inadmissible seed or unsupported answer form
        seed += 1
    return out


def pinned(spec: str) -> dict:
    """topic.slug:seed, rendered even if a record already uses it (e.g. an unsent draft)."""
    name, _, seed = spec.rpartition(":")
    return instance(name, int(seed))


def run(items: list[dict], n_sol: int, n_sonnet: int, run_dir: Path, fake: bool,
        sonnet_via: str = "cli") -> list[dict]:
    key = None if fake or not n_sol else recall._openai_key()
    jobs = [(it, "sol", k) for it in items for k in range(n_sol)]
    jobs += [(it, "sonnet", k) for it in items for k in range(n_sonnet)]

    def one(job):
        it, who, k = job
        prompt = it["question"] + recall.SUFFIX
        if fake:
            res = {"ok": True, "text": f"Final answer: {it['reference'].strip('$')}",
                   "model": "fake"}
        else:
            ask_sonnet = recall.ask_sonnet_api if sonnet_via == "api" else recall.ask_sonnet
            res = recall.ask_sol(prompt, key) if who == "sol" else ask_sonnet(prompt)
        lab, final = grade(it["ref"], res.get("text", "")) if res.get("ok") else ("error", None)
        return {"iid": it["iid"], "who": who, "k": k, "prompt": prompt, "time": now(),
                "via": sonnet_via if who == "sonnet" else "openai", **res,
                "final": final, "label": lab}

    rows = []
    with ThreadPoolExecutor(4) as pool, (run_dir / "calls.jsonl").open(
            "a", encoding="utf-8", newline="\n") as out:
        for r in pool.map(one, jobs):
            out.write(json.dumps(r, ensure_ascii=True) + "\n")
            out.flush()
            rows.append(r)
    return rows


def summarize(items: list[dict], rows: list[dict]) -> dict:
    out = {}
    for it in items:
        s = {"generator": it["generator"], "seed": it["seed"], "reference": it["reference"]}
        wrong = 0
        for who in WHO:
            rs = [r for r in rows if r["iid"] == it["iid"] and r["who"] == who]
            if rs:
                c = Counter(r["label"] for r in rs)
                wrong += c["wrong"]
                s[who] = {"counts": dict(c), "wrong_answers": [r["final"] for r in rs
                                                              if r["label"] == "wrong"]}
        s["candidate"] = wrong > 0
        if wrong:
            s["emit"] = f"python -m tools gen emit {it['generator']} --seed {it['seed']}"
        out[it["iid"]] = s
    return out


def _regrade(items: list[dict], rows: list[dict]) -> None:
    refs = {it["iid"]: it["ref"] for it in items}
    for r in rows:
        if r.get("ok"):
            r["label"], r["final"] = grade(refs[r["iid"]], r.get("text", ""))


def _via(p) -> None:
    p.add_argument("--sonnet-via", choices=("cli", "api"), default="cli",
                   help="cli: claude -p (Claude Code login); api: Anthropic API "
                        "(ANTHROPIC_API_KEY, neutral system prompt)")


def register(sub) -> None:
    p = sub.add_parser("sweep-screen", help="search generator seeds for baseline failures")
    p.add_argument("--run-id", required=True)
    p.add_argument("--generator", action="append", default=[], help="topic.slug")
    p.add_argument("--pin", action="append", default=[],
                   help="topic.slug:seed, an exact instance (e.g. an unsent draft's seed)")
    p.add_argument("--count", type=int, default=5, help="fresh seeds per generator")
    p.add_argument("--start", type=int, default=1000, help="first seed to try")
    p.add_argument("--sol", type=int, default=2)
    p.add_argument("--sonnet", type=int, default=2)
    _via(p)
    c = sub.add_parser("sweep-confirm", help="resend screen candidates n more times")
    c.add_argument("--run-id", required=True)
    c.add_argument("--from", dest="src", required=True)
    c.add_argument("--n", type=int, default=10)
    c.add_argument("--min-wrong", type=int, default=1)
    c.add_argument("--seed", type=int, action="append", help="limit to these seeds")
    _via(c)
    c.add_argument("--sol", action=argparse.BooleanOptionalAction, default=True)
    c.add_argument("--sonnet", action=argparse.BooleanOptionalAction, default=True)
    sub.add_parser("sweep-report", help="regrade and summarize a sweep run").add_argument(
        "--run-id", required=True)


def _load_items(run_dir: Path) -> list[dict]:
    return json.loads((run_dir / "questions.json").read_text("utf-8"))


def execute(a, cfg, fake: bool) -> int:
    runs = cfg.path("runs")
    run_dir = runs / a.run_id
    if a.cmd == "sweep-report":
        items = _load_items(run_dir)
        rows = [json.loads(x) for x in (run_dir / "calls.jsonl").read_text("utf-8").splitlines()]
        _regrade(items, rows)
        print(json.dumps(summarize(items, rows), indent=1))
        return 0
    if (run_dir / "calls.jsonl").exists():
        raise FileExistsError(f"{run_dir} already has calls; use a new run id")
    if a.cmd == "sweep-screen":
        items = [it for g in a.generator for it in instances(g, a.count, a.start)]
        for spec in a.pin:
            try:
                items.append(pinned(spec))
            except ValueError as e:
                print(f"skipping {spec}: {e}")
        n_sol, n_sonnet = a.sol, a.sonnet
    else:
        src = runs / a.src
        prev = _load_items(src)
        rows = [json.loads(x) for x in (src / "calls.jsonl").read_text("utf-8").splitlines()]
        _regrade(prev, rows)
        bad = Counter(r["iid"] for r in rows if r["label"] == "wrong")
        items = [it for it in prev if bad[it["iid"]] >= a.min_wrong
                 and (not a.seed or it["seed"] in a.seed)]
        for it in items:  # the generator must still render exactly the frozen text
            prompt, _ = render(it["generator"], it["seed"])
            if hashlib.sha256(prompt.encode()).hexdigest() != it["sha256"]:
                raise ValueError(f"{it['iid']}: generator no longer renders the frozen text")
        n_sol, n_sonnet = (a.n if a.sol else 0), (a.n if a.sonnet else 0)
    if not items:
        print("no instances to send")
        return 1
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "questions.json").write_text(json.dumps(items, indent=2), "utf-8")
    rows = run(items, n_sol, n_sonnet, run_dir, fake, a.sonnet_via)
    res = {"run_id": a.run_id, "kind": a.cmd, "source": getattr(a, "src", None),
           "finished": now(), "fake": fake, "sol_model": recall.SOL_MODEL,
           "sonnet_model": recall.SONNET_MODEL, "sonnet_via": a.sonnet_via,
           "summary": summarize(items, rows)}
    (run_dir / "results.json").write_text(json.dumps(res, indent=2), "utf-8")
    print(json.dumps(res["summary"], indent=1))
    return 0
