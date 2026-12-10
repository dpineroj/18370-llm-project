"""Build decision.md from scope.md plus the course scope evidence (2026-12-09).

Scope of "material from this course" = the union of
  1. the class website's "Topics Covered in the Class" (syllabus.md here),
  2. the official topic list in reference/diversity_prompt.md (A1-A9),
  3. the topics of the 147 assigned problems (problems/).
A flag is a real risk only when its topic is in none of the three, or the question
has no control content.
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_scope  # noqa: E402

Q = dict(run_scope.questions())
ROWS = {m[0]: m[1:] for m in re.findall(
    r"\| (Q[23]-\d+) \| (\w+) \| (\w+) \| (.*?) \|\n", (HERE / "scope.md").read_text("utf-8"))}

# Q2: in none of syllabus / official list / problem set, or no control content.
DROP_Q2 = {
    "Q2-123": "modular-arithmetic delay puzzle (no control content)",
    "Q2-311": "backlash geometry, no dynamics (no control content)",
    "Q2-531": "braking-distance mechanics (no control content)",
    "Q2-536": "noise covariance of a differencer (signal processing)",
    "Q2-128": "finite escape time of a nonlinear ODE",
    "Q2-060": "describing function (nonlinear)",
    "Q2-187": "describing function (nonlinear)",
    "Q2-418": "describing function (nonlinear)",
    "Q2-111": "relay thermostat with hysteresis (nonlinear)",
    "Q2-308": "sliding mode / Filippov (nonlinear)",
    "Q2-242": "dead-zone actuator (nonlinear)",
    "Q2-523": "dead-zone actuator (nonlinear)",
    "Q2-137": "backlash/hysteresis sensor (nonlinear)",
    "Q2-319": "feedback linearisation (nonlinear)",
    "Q2-145": "reset-map basins of attraction (hybrid)",
    "Q2-309": "reset compensator (hybrid)",
    "Q2-277": "control allocation",
    "Q2-278": "control allocation",
    "Q2-528": "control allocation",
    "Q2-313": "MIMO transmission zeros",
    "Q2-314": "MIMO transmission zeros",
    "Q2-082": "switched/periodic stability",
    "Q2-113": "periodic time-varying system",
    "Q2-127": "time-varying stability",
    "Q2-316": "switched periodic monodromy",
    "Q2-352": "switched periodic orbit",
    "Q2-489": "time-varying stability",
    "Q2-301": "multirate lifting",
    "Q2-106": "packet-loss sampled data",
    "Q2-107": "quantised sampled data",
    "Q2-329": "parameter identifiability",
    "Q2-130": "passivity / positive realness",
    "Q2-356": "Abel summation of a z-series",
    "Q2-283": "Dirac coefficient of an ideal differentiator",
    "Q2-331": "robust forward invariance",
    "Q2-327": "continuum of equilibria",
    "Q2-210": "spectral factorisation from magnitude data",
    "Q2-348": "group delay from frequency-response data",
    "Q2-346": "impulse-response moments",
    "Q2-315": "internal-model annihilator design",
    "Q2-075": "time-optimal reachability under saturation",
    "Q2-312": "rate-limited exact tracking",
    "Q2-325": "bounded-actuation tracking feasibility",
    "Q2-072": "finite-dimensional realisation of a pure delay",
}

# Cleared by the class syllabus although the auditor flagged them.
CLEARED_BY_SYLLABUS = {
    "Q2-196": "LQR (11/4, 11/9)",
    "Q2-534": "minimum-energy control (LQR / optimisation-based control, 11/4)",
    "Q2-355": "quadratic-cost gain optimisation (LQR, 11/4)",
    "Q2-299": "controllability Gramian (10/19)",
    "Q2-049": "minimum-energy reachability (controllability Gramian, 10/19)",
    "Q2-093": "reduced-order observer (state estimator, 10/21)",
    "Q2-097": "observer-based regulator (estimator-controller co-design, 11/2)",
    "Q2-468": "Luenberger observer (state estimator, 10/21)",
    "Q2-471": "observer-based state feedback (separation, 11/2)",
    "Q3-031": "energy-optimal control (optimisation-based control, 11/4)",
    "Q3-021": "covariance-weighted state reconstruction (state estimation, 10/28; Kalman, 11/11)",
    "Q3-014": "observer gain design (state estimator, 10/21)",
}

RISK_Q3 = {
    "Q3-060": "describing function: nonlinear, in none of syllabus, topic list or problem set. Highest risk.",
    "Q3-016": "quantised nonlinear servo: nonlinear, not on the syllabus.",
    "Q3-025": "recovering A from samples via the matrix logarithm: uses the ODE solution (10/19), but identification is not taught.",
    "Q3-032": "McMillan-degree model matching: state-space realisation (9/28) adjacent; minimal-degree matching is not taught.",
    "Q3-004": "optimal prediction of a moving-average sequence: estimation (Kalman, 11/11) adjacent, but time-series prediction is not taught.",
}


def snippet(k, n):
    return re.sub(r"\s+", " ", Q[k])[:n].replace("|", "/") + "..."


def main():
    for k in [*DROP_Q2, *CLEARED_BY_SYLLABUS, *RISK_Q3]:
        assert k in ROWS, k
    L = ["# Criterion (a) decision sheet, 2026-12-09", "",
         "Criterion (a): \"be a control theory question, drawing on material from this course.\"", "",
         "Evidence for \"this course\": the class website's topic list (syllabus.md), the official topic list in",
         "reference/diversity_prompt.md (A1-A9: modeling, transfer functions, time response, stability tests, root locus,",
         "frequency response, state space, controller design, discrete time), and the 147 assigned problems (which also cover",
         "Lyapunov functions, robustness/uncertainty, the Bode sensitivity integral, windup, op-amp and RLC circuits).",
         "The gpt-5.4 audit (scope.md) flagged 133 of 600 against a generic introductory course.", "",
         f"## Q2: proposed removals ({len(DROP_Q2)})", "",
         "In none of the three sources, or not a control question. Q2 is far above its threshold (537 vs 60) and the",
         "leaderboard top (187), so a removal costs nothing and removes a possible -1.", "",
         "| ID | Why | Question (start) |", "|---|---|---|"]
    L += [f"| {k} | {v} | {snippet(k, 140)} |" for k, v in DROP_Q2.items()]
    L += ["", f"## Q3: at risk ({len(RISK_Q3)}), your call", "",
          "A Q3 question is worth +1 if the baseline misses it and -1 if judged malformed, so keeping one pays off unless",
          "it is more likely than not to be ruled out of scope. Q3 stands at 63 against a leaderboard top of 57.", "",
          "| ID | Why | Question (start) |", "|---|---|---|"]
    L += [f"| {k} | {v} | {snippet(k, 160)} |" for k, v in RISK_Q3.items()]
    L += ["", f"## Flagged by the auditor but cleared by the class syllabus ({len(CLEARED_BY_SYLLABUS)} examples)", "",
          "| ID | Taught as |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in CLEARED_BY_SYLLABUS.items()]
    rest = len(ROWS) - len(DROP_Q2) - len(RISK_Q3)
    L += ["", f"The other {rest} flags (including those above) are in the syllabus, the official topic list or the problem",
          "set. Full list with the auditor notes: scope.md."]
    (HERE / "decision.md").write_text("\n".join(L) + "\n", "utf-8")
    print(len(DROP_Q2), len(RISK_Q3), len(ROWS))


if __name__ == "__main__":
    main()
