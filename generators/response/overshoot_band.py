"""Damping threshold for relative overshoot. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Damping threshold for relative overshoot",
    "family": "overshoot-band",
    "axis_a": "A3",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {
    "underdamped": "Damping ratio lies strictly between zero and one.",
    "fractional overshoot": "Peak excess relative to final value.",
}


def render(seed):
    n = Random(seed).randint(2, 5)
    assert n >= 2
    return (
        f"A standard underdamped second-order low-pass servo has unit DC gain, no zeros, "
        f"natural frequency {n} rad/s and zero initial state. For a unit step, require "
        f"fractional overshoot (peak excess divided by final value) at most $e^{{-\\pi/{n}}}$. "
        "Within $0<\\zeta<1$ the admissible range is $b\\leq\\zeta<1$. "
        "Give the exact lower endpoint $b$; radicals are allowed.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # First peak of the step response has relative excess exp(-pi*zeta/sqrt(1-zeta**2)).
    return 1 / sp.sqrt(n * n + 1)


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm
    from scipy.optimize import brentq, minimize_scalar

    from verify._lib.answer import numbers_match

    def excess(z):
        a = np.array([[0, 1], [-n * n, -2 * z * n]])

        def residual(t):
            return (expm(a * t) @ np.array([1.0, 0.0]))[0]

        return -minimize_scalar(residual, bounds=(1 / n, 6 / n), method="bounded").fun

    limit = np.exp(-np.pi / n)
    z = brentq(lambda v: excess(v) - limit, 0.05, 0.65)
    assert numbers_match(excess(z), limit, atol=1e-10, rtol=0)
    return z
