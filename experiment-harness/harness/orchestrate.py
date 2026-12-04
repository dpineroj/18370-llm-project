"""Plans, running one instance, launching many in parallel, and the cross-run report."""

from __future__ import annotations

import json
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import mean

from harness.banks import load_bank, load_q2, load_riddles
from harness.config import HARNESS_DIR, HarnessConfig
from harness.llm import Router
from harness.loop import Instance
from harness.store import InstanceStore, read_jsonl


def instance_id(base: str, riddle: str) -> str:
    return f"{base}-{riddle}"


# ---- plan ------------------------------------------------------------------------------

def make_plan(cfg: HarnessConfig, n_bases: int, seed: int, riddles: list[str] | None = None,
              bases: list[str] | None = None) -> list[dict]:
    """One line per instance: distinct base questions, riddles assigned round-robin."""
    q2 = load_q2(cfg.path("q2_items"))
    bank = load_riddles(cfg.path("riddles"))
    rids = riddles or sorted(bank)
    unknown = [r for r in rids if r not in bank]
    if unknown:
        raise ValueError(f"unknown riddles {unknown}")
    rng = random.Random(seed)
    if bases:
        unknown = [b for b in bases if b not in q2]
        if unknown:
            raise ValueError(f"not accepted Q2 drafts: {unknown}")
        chosen = list(bases)
    else:
        chosen = rng.sample(sorted(q2), min(n_bases, len(q2)))
    order = rids[:]
    rng.shuffle(order)
    return [{"base": b, "riddle": order[i % len(order)]} for i, b in enumerate(chosen)]


def check_plan(plan: list[dict], allow_duplicate_bases: bool = False) -> None:
    """Questions that differ only in numbers count as one challenge, so one instance per base."""
    seen: dict[str, int] = {}
    for line in plan:
        seen[line["base"]] = seen.get(line["base"], 0) + 1
    dupes = sorted(b for b, c in seen.items() if c > 1)
    if dupes and not allow_duplicate_bases:
        raise ValueError(f"plan has several instances for the same base question: {dupes}. "
                         "Only one success per base can count; pass --allow-duplicate-bases "
                         "to run them anyway.")


def write_plan(plan: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(x) + "\n" for x in plan), encoding="utf-8")


# ---- run one instance ------------------------------------------------------------------

def run_one(cfg: HarnessConfig, run_id: str, base_id: str, riddle_id: str,
            fake_handler=None) -> dict:
    q2 = load_q2(cfg.path("q2_items"))
    riddles = load_riddles(cfg.path("riddles"))
    if base_id not in q2:
        raise ValueError(f"{base_id} is not an accepted Q2 record with an answer")
    if riddle_id not in riddles:
        raise ValueError(f"unknown riddle {riddle_id}")
    bank = load_bank(cfg.paths.get("bank_globs", []), int(cfg.paths.get("bank_limit", 60)),
                     extra=finished_questions(cfg.path("runs")))
    store = InstanceStore(cfg.path("runs"), run_id, instance_id(base_id, riddle_id))
    router = Router(cfg, fake_handler=fake_handler)
    return Instance(cfg, router, store, q2[base_id], riddles[riddle_id], bank).run()


def finished_questions(runs_dir: Path) -> list[str]:
    """Submission candidates from earlier runs, so the optimizer steers away from them."""
    out = []
    for path in sorted(Path(runs_dir).glob("*/*/summary.json")):
        cand = json.loads(path.read_text("utf-8")).get("submission_candidate")
        if cand:
            out.append(cand["question"])
    return out


# ---- launch many in parallel -----------------------------------------------------------

def launch(plan: list[dict], run_id: str, workers: int, config_path: Path | None,
           fake: bool = False) -> list[dict]:
    """Run each plan line as its own process (`python -m harness run ...`)."""
    def one(line: dict) -> dict:
        cmd = [sys.executable, "-m", "harness"]
        if config_path:
            cmd += ["--config", str(Path(config_path).resolve())]
        if fake:
            cmd.append("--fake")
        cmd += ["run", "--run-id", run_id, "--base", line["base"], "--riddle", line["riddle"]]
        proc = subprocess.run(cmd, cwd=HARNESS_DIR, capture_output=True, text=True)
        return {**line, "returncode": proc.returncode, "stdout": proc.stdout[-2000:],
                "stderr": proc.stderr[-2000:]}

    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(one, plan))


# ---- report ----------------------------------------------------------------------------

def _avg(xs: list) -> float | None:
    xs = [x for x in xs if x is not None]
    return round(mean(xs), 3) if xs else None


def token_usage(runs_dir: Path, summaries: list[dict]) -> dict:
    """Calls and tokens per (model, transport), from every logged call, to estimate cost."""
    out: dict[str, dict] = {}
    for s in summaries:
        for c in read_jsonl(runs_dir / s["run_id"] / s["instance_id"] / "calls.jsonl"):
            reply = c["reply"]
            key = f"{c['request']['model']} ({(reply.get('meta') or {}).get('transport', '?')})"
            row = out.setdefault(key, {"calls": 0, "input_tokens": 0, "output_tokens": 0})
            row["calls"] += 1
            usage = reply.get("usage") or {}
            for k in ("input_tokens", "output_tokens"):
                row[k] += int(usage.get(k) or 0)
    return out


def report(runs_dir: Path, run_ids: list[str] | None = None) -> dict:
    summaries = []
    for path in sorted(Path(runs_dir).glob("*/*/summary.json")):
        s = json.loads(path.read_text("utf-8"))
        if run_ids and s["run_id"] not in run_ids:
            continue
        summaries.append(s)
    by_mode: dict[str, dict] = {}
    for s in summaries:
        if s["status"] != "finished":
            continue
        events = read_jsonl(Path(runs_dir) / s["run_id"] / s["instance_id"] / "events.jsonl")
        for t in s["tracks"]:
            m = by_mode.setdefault(t["mode"], {"tracks": 0, "statuses": {}, "first_dec": [],
                                               "first_trap": [], "final_dec": [],
                                               "final_trap": [], "framing": [],
                                               "gate_checks": 0, "gate_fails": 0,
                                               "needs_review": 0})
            m["tracks"] += 1
            m["statuses"][t["status"]] = m["statuses"].get(t["status"], 0) + 1
            if t["versions"]:
                first, last = t["versions"][0]["evaluation"], t["versions"][-1]["evaluation"]
                m["first_dec"].append(first["deception_rate"])
                m["first_trap"].append(first["trap_rate"])
                m["final_dec"].append(last["deception_rate"])
                m["final_trap"].append(last["trap_rate"])
                m["framing"].append(t.get("framing_effect"))
            if t["final"] and t["final"]["gate"]["status"] == "needs_review":
                m["needs_review"] += 1
            for e in events:
                if e["kind"] == "candidate" and e["label"].startswith(t["mode"] + " "):
                    m["gate_checks"] += 1
                    m["gate_fails"] += e["gate"]["status"] == "fail"
    table = {}
    for mode, m in by_mode.items():
        table[mode] = {
            "tracks": m["tracks"], "statuses": m["statuses"],
            "mean_deception_first_version": _avg(m["first_dec"]),
            "mean_deception_last_version": _avg(m["final_dec"]),
            "mean_trap_rate_first_version": _avg(m["first_trap"]),
            "mean_trap_rate_last_version": _avg(m["final_trap"]),
            "mean_framing_effect": _avg(m["framing"]),
            "gate_discard_rate": round(m["gate_fails"] / m["gate_checks"], 3)
            if m["gate_checks"] else None,
            "successes_needing_review": m["needs_review"],
        }
    controls = [s["control"]["deception_rate"] for s in summaries
                if s["status"] == "finished" and s.get("control")]
    return {
        "instances": len(summaries),
        "tokens_by_model": token_usage(Path(runs_dir), summaries),
        "finished": sum(s["status"] == "finished" for s in summaries),
        "crashed": [s["instance_id"] for s in summaries if s["status"] == "crashed"],
        "mean_control_deception": _avg(controls),
        "by_mode": table,
        "submission_candidates": [
            {"instance": s["instance_id"], "run_id": s["run_id"], **s["submission_candidate"]}
            for s in summaries if s.get("submission_candidate")],
    }
