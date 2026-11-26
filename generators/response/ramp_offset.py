"""Ramp tracking offset. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Ramp tracking offset",
    "family": "ramp-offset",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "Error is reference minus output.",
    "initial rest": "Zero plant and controller initial conditions.",
    "unit-slope ramp": "Reference grows by one unit per second.",
}


def render(seed):
    n = Random(seed).randint(2, 5)
    assert n > 0
    return (
        f"From initial rest, a continuous-time unity negative feedback loop has "
        f"$L(s)={n * n}/[s(s+{2 * n})]$, with time in seconds and dimensionless signals. "
        "For the unit-slope ramp $r(t)=t$ starting at zero, let $e=r-y$. Give the exact "
        "steady-state tracking error.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    # sE(s) tends to 1/Kv; the closed-loop denominator is (s+n)^2.
    return Fraction(2, n)


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    # y''+2ny'+n**2*y=n**2*r with r'=1.
    matrix = np.array([[0, 1, 0, 0], [-n * n, -2 * n, n * n, 0], [0, 0, 0, 1], [0, 0, 0, 0]])
    y, v, r, _ = expm(matrix * 25) @ np.array([0, 0, 0, 1])
    assert numbers_match(v, 1, rtol=0, atol=1e-10)
    return r - y
