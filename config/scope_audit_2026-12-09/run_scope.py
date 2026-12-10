"""Criterion (a) scope audit of every submitted Q2 and Q3 question (2026-12-09).

The official diversity prompt reports only topic counts (Q2 A10=24, Q3 A10=2),
not which questions fell in A10 ("Other"). This labels each question with the
official Axis A topic list and judges whether it is control theory drawing on
material from an introductory undergraduate control course (criterion (a) of
the project PDF). Reads the exact text of submission_claude_fc.md. gpt-5.4,
reasoning high, via the cached ask() of q3/reviews/final_2026-12-09/run_checks.py.

Usage: python run_scope.py
"""

import importlib.util
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location(
    "run_checks", ROOT / "q3/reviews/final_2026-12-09/run_checks.py")
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)
rc.OUT = HERE  # cache prompts and replies in this folder

CHUNK = 15

PROMPT = """You are checking questions submitted for an undergraduate course project in 18-370 Fundamentals of Control (an introductory feedback-control course). The project rules say each question must "be a control theory question, drawing on material from this course". The course's own topic list is:
  A1  Modeling and system representation (ODEs, block diagrams, linearization)
  A2  Transfer functions, poles and zeros
  A3  Time-domain response (transient specs, steady-state error, final value)
  A4  Stability tests (Routh-Hurwitz, pole location, BIBO)
  A5  Root locus
  A6  Frequency response (Bode, Nyquist, gain and phase margin)
  A7  State-space (controllability, observability, eigenvalues, canonical forms)
  A8  Controller design (P, PI, PD, PID, lead/lag, pole placement)
  A9  Discrete-time and sampling
  A10 Other (name it)

For each question, give its single best topic label, then a scope verdict:
  IN          clearly control theory at the level of an introductory feedback-control course
  BORDERLINE  control-related but plausibly beyond or beside such a course (name what is beyond it)
  OUT         not really a control question (e.g. pure signals-and-systems, pure math, circuits, mechanics with no control content)

Reply with exactly one line per question, in order, in this form:
<ID> | <A-label> | <IN, BORDERLINE or OUT> | <for A10, BORDERLINE or OUT: the topic and the reason in one sentence; otherwise ->
Judge only scope, not correctness or clarity. No other text.
"""


def questions():
    text = (ROOT / "submission_claude_fc.md").read_text("utf-8")
    out = []
    for qid, body in re.findall(r"(?ms)^### (Q[23]-\d+)\s*\n(.*?)(?=^### |^## )", text):
        q = re.search(r"\*\*Question:\*\*\n(.*?)\n\*\*(?:Model answer|Correct Answer):\*\*",
                      body, re.S).group(1)
        if qid != "Q2-000":  # the template's worked example, not an entry
            out.append((qid, q.strip()))
    return out


def main():
    rows = questions()
    chunks = [rows[i:i + CHUNK] for i in range(0, len(rows), CHUNK)]
    prompts = [PROMPT + "".join(f"\n=== {i} ===\n{q}\n" for i, q in c) for c in chunks]
    with ThreadPoolExecutor(4) as ex:
        replies = list(ex.map(rc.ask, prompts, [f"scope_{k + 1:02d}" for k in range(len(chunks))]))
    got = {}
    for t in replies:
        for m in re.finditer(r"(?m)^\s*\**(Q[23]-\d+)\**\s*\|\s*(A\d+)\s*\|\s*(\w+)\s*\|\s*(.*)$", t):
            got[m.group(1)] = (m.group(2), m.group(3).upper(), m.group(4).strip())
    lines = ["# Criterion (a) scope audit (gpt-5.4, high), 2026-12-09", "",
             "Exact question text from submission_claude_fc.md, labelled with the official topic list.", ""]
    flagged = [(q, *got.get(q, ("?", "MISSING", ""))) for q, _ in rows]
    flagged = [r for r in flagged if r[1] in ("A10", "?") or r[2] != "IN"]
    counts = {}
    for a, v, _ in got.values():
        counts[v] = counts.get(v, 0) + 1
    lines.append(f"{len(rows)} questions; verdicts {counts}; "
                 f"{len(rows) - len(got)} missing; {len(flagged)} listed below (A10 or not IN).")
    lines += ["", "| ID | Topic | Scope | Note |", "|---|---|---|---|"]
    lines += [f"| {q} | {a} | {v} | {n.replace('|', '/')} |" for q, a, v, n in flagged]
    (HERE / "scope.md").write_text("\n".join(lines) + "\n", "utf-8")
    print(lines[4])


if __name__ == "__main__":
    main()
