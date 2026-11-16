"""Tiny helper shared by verify/<tier>/NN.py scripts: record checks, print a PASS/FAIL summary."""

from __future__ import annotations

import sys


class Checks:
    def __init__(self, problem_id: str):
        self.problem_id = problem_id
        self.results: list[tuple[str, bool, str]] = []

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        ok = bool(ok)
        self.results.append((name, ok, detail))
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))
        return ok

    def finish(self) -> None:
        if not self.results:
            print(f"{self.problem_id}: FAIL (zero checks executed)")
            sys.exit(1)
        failed = [n for n, ok, _ in self.results if not ok]
        print("-" * 60)
        if failed:
            print(f"{self.problem_id}: FAIL ({len(failed)} of {len(self.results)} checks failed)")
            for n in failed:
                print(f"  failed: {n}")
            sys.exit(1)
        print(f"{self.problem_id}: PASS (all {len(self.results)} checks passed)")
        sys.exit(0)
