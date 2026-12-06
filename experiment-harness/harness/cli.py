"""Command line: python -m harness {plan,run,launch,report,riddles}, run from experiment-harness."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

from harness import demo, pairs, recall, sweep
from harness.banks import load_riddles
from harness.config import ROLES, load_config
from harness.orchestrate import check_plan, launch, make_plan, report, run_one, write_plan


def _cfg(args):
    overrides = {"roles": {r: {"transport": "fake"} for r in ROLES}} if args.fake else None
    return load_config(Path(args.config) if args.config else None, overrides)


def _read_plan(path: str) -> list[dict]:
    return [json.loads(x) for x in Path(path).read_text("utf-8").splitlines() if x.strip()]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="harness", description=__doc__)
    ap.add_argument("--config", help="YAML file overriding config/default.yaml")
    ap.add_argument("--fake", action="store_true",
                    help="use the scripted fake model for every role (no API calls)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    recall.register(sub)
    pairs.register(sub)
    sweep.register(sub)

    p = sub.add_parser("plan", help="pick base questions and riddles; write a plan file")
    p.add_argument("--bases", type=int, default=10, help="number of base questions to sample")
    p.add_argument("--base", action="append", help="use these Q2 drafts instead of sampling")
    p.add_argument("--riddle", action="append", help="restrict to these riddle ids")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--out", required=True, help="plan file to write (JSON lines)")

    r = sub.add_parser("run", help="run one instance (one base question + one riddle)")
    r.add_argument("--run-id", required=True)
    r.add_argument("--base", required=True, help="accepted Q2 draft id, e.g. d412")
    r.add_argument("--riddle", required=True, help="riddle id, e.g. R01")

    la = sub.add_parser("launch", help="run every plan line as a parallel process")
    la.add_argument("plan")
    la.add_argument("--run-id", help="default: a timestamp")
    la.add_argument("--workers", type=int, default=4)
    la.add_argument("--allow-duplicate-bases", action="store_true")

    rep = sub.add_parser("report", help="aggregate finished instances")
    rep.add_argument("--run-id", action="append", help="limit to these run ids")

    sub.add_parser("riddles", help="validate and list the riddle bank")

    a = ap.parse_args(argv)
    cfg = _cfg(a)
    if a.cmd in pairs.COMMANDS:
        return pairs.execute(a, cfg, a.fake)
    if a.cmd in ("recall-screen", "recall-report"):
        return recall.execute(a, cfg, a.fake)
    if a.cmd in ("sweep-screen", "sweep-confirm", "sweep-report"):
        return sweep.execute(a, cfg, a.fake)

    if a.cmd == "plan":
        plan = make_plan(cfg, a.bases, a.seed, a.riddle, a.base)
        check_plan(plan)
        write_plan(plan, Path(a.out))
        print(f"wrote {len(plan)} instances to {a.out}")
    elif a.cmd == "run":
        s = run_one(cfg, a.run_id, a.base, a.riddle,
                    fake_handler=demo.handler if a.fake else None)
        print(json.dumps({"instance": s["instance_id"], "status": s["status"],
                          "tracks": {t["mode"]: t["status"] for t in s["tracks"]},
                          "submission_candidate": s["submission_candidate"]}, indent=2))
    elif a.cmd == "launch":
        plan = _read_plan(a.plan)
        check_plan(plan, a.allow_duplicate_bases)
        run_id = a.run_id or datetime.now(UTC).strftime("run-%Y%m%d-%H%M%S")
        results = launch(plan, run_id, a.workers, a.config, fake=a.fake)
        failed = [x for x in results if x["returncode"] != 0]
        for x in failed:
            print(f"FAILED {x['base']}-{x['riddle']}: {x['stderr'].strip()[-500:]}",
                  file=sys.stderr)
        print(f"run {run_id}: {len(results) - len(failed)} finished, {len(failed)} failed")
        print(f"results under {cfg.path('runs') / run_id}")
        return 1 if failed else 0
    elif a.cmd == "report":
        print(json.dumps(report(cfg.path("runs"), a.run_id), indent=2))
    elif a.cmd == "riddles":
        for r_ in load_riddles(cfg.path("riddles")).values():
            tag = " [placeholder]" if r_.placeholder else ""
            print(f"{r_.id}  {r_.name}{tag}")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

