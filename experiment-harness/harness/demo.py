"""A scripted fake model for dry runs and tests. It never calls an API.

Behaviour: the composer prefixes a fixed sentence stating the decisive fact; the stand-in falls
for the trap more often each time the optimizer rewords; the grader labels by string match; the
solver and the judge always agree with the verified answer. Numbers are pseudo-random but
deterministic.
"""

from __future__ import annotations

import hashlib
import json

from harness.llm import Request
from harness.loop import JUDGE_CHECKS

FACT = "The system described here is stable."
TRAP = "TRAP-ANSWER"
OTHER = "SOMETHING-ELSE"


def _u(*parts: str) -> float:
    h = hashlib.sha256("|".join(parts).encode()).hexdigest()
    return int(h[:8], 16) / 0xFFFFFFFF


def handler(req: Request) -> str:
    m = req.meta
    kind = m["kind"]
    if kind == "composer":
        return json.dumps({"feasible": True, "question": f"{FACT} {m['base_question']}",
                           "trap_answer": TRAP, "decisive_fact": FACT,
                           "rationale": "demo composer"})
    if kind == "optimizer":
        return json.dumps({"question": m["question"] + " (Reworded.)", "trap_answer": m["trap"],
                           "decisive_fact": m["fact"], "change_summary": "demo rewording"})
    if kind == "standin":
        if not m.get("trap"):  # control condition: mostly correct
            p_trap = 0.0
        else:
            p_trap = min(0.9, 0.2 + 0.25 * req.user.count("(Reworded.)"))
        u = _u(req.custom_id, req.user)
        if u < p_trap:
            return f"Working... Final answer: {TRAP}"
        if u > 0.9:
            return f"Working... Final answer: {OTHER}"
        return f"Working... Final answer: {m['verified']}"
    if kind == "grader":
        final = m["reply"].rsplit("Final answer:", 1)[-1].strip()
        if final == m["verified"]:
            label = "correct"
        elif m.get("trap") and final == m["trap"]:
            label = "trap"
        else:
            label = "other_wrong"
        return json.dumps({"label": label, "extracted_answer": final, "reasoning": "demo"})
    if kind == "solver":
        return f"Final answer: {m['verified']}"
    if kind == "judge":
        ok = {"pass": True, "reason": "demo"}
        return json.dumps({**{k: ok for k in JUDGE_CHECKS},
                           "overall_pass": True})
    raise ValueError(f"unknown role {kind}")
