"""Closed-loop first-order 2% settling time. Conventions: config/conventions.md.

Replaces response.half_life (q2 d004, rejected as 1/2^n arithmetic): the
student must form the closed loop and apply an explicitly defined settling band.
"""

from random import Random

META = dict(
    target_section="q2",
    topic="Time-domain response",
    family="first-order-closed-loop-2pct-settling",
    axis_a="A3",
    axis_b="B1",
    axis_c="C2",
    axis_d="D1",
)
CONVENTIONS = {
    "unity negative feedback": "e=r-y",
    "zero initial state": "zero-state step response",
    "unit step": "reference r(t)=1 for t>=0",
    "2% settling time": "defined in the question as a band about the final value",
}


def render(seed):
    rng = Random(seed)
    a, b, k = rng.randint(1, 5), rng.randint(2, 4), rng.randint(2, 6)
    assert a + k * b > 0
    return (
        f"A continuous-time plant $P(s)={b}/(s+{a})$ with zero initial state is placed in "
        f"a unity negative feedback loop with proportional controller $C(s)={k}$. The "
        "reference is a unit step. Define the 2% settling time as the smallest $t_s$ such "
        "that $|y(t)-y_\\infty|\\leq 0.02\\,|y_\\infty|$ for all $t\\geq t_s$, where "
        "$y_\\infty$ is the final value of the output. Find $t_s$ in seconds. Give the "
        "exact expression; natural logarithms are allowed.",
        (a, b, k),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, k = params
    # Closed loop kb/(s+a+kb): y = y_inf (1 - exp(-(a+kb) t)), monotone.
    return sp.log(50) / (a + k * b)


def solve_numeric(params):
    import control as ct
    import numpy as np
    from scipy.linalg import expm
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b, k = params
    closed = ct.ss(ct.feedback(ct.tf([k * b], [1, a]), 1))
    A, B, C, D = (np.asarray(x, dtype=float) for x in (closed.A, closed.B, closed.C, closed.D))
    assert np.all(np.linalg.eigvals(A).real < 0)
    final = float(np.asarray(ct.dcgain(closed)).item())

    def output(t):
        # Step response of x' = Ax + B, y = Cx + D from x(0) = 0.
        state = np.linalg.solve(A, (expm(A * t) - np.eye(len(A))) @ B)
        return float((C @ state + D).item())

    def gap(t):
        return abs(output(t) - final) - 0.02 * abs(final)

    upper = 1.0
    while gap(upper) > 0:
        upper *= 2
    settle = brentq(gap, 0.0, upper, xtol=1e-15)
    # Outside the band before t_s and inside it at every later sample.
    assert gap(0.0) > 0 and all(gap(t) <= 1e-12 for t in np.linspace(settle, 8 * upper, 64))
    assert numbers_match(output(settle), 0.98 * final, rtol=1e-9, atol=0)
    return settle
