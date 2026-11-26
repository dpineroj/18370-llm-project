"""First peak time of a standard underdamped step. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "First peak time of a standard underdamped step",
    "family": "first-peak-clock",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "no zeros": "Standard second-order low-pass step.",
    "first peak": "Earliest positive local maximum.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A stable underdamped second-order low-pass servo has positive DC gain, no "
        f"zeros, and damped angular frequency {n} rad/s. Starting from rest, apply a "
        f"positive unit step. Give the first peak time in seconds in exact form; pi "
        f"is allowed.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.pi / n


def solve_numeric(n):
    import numpy as np

    # Any positive decay rate gives the same derivative zeros. Use unit decay here.
    from scipy.linalg import expm
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a = np.array([[0.0, 1.0], [-(n * n + 1), -2.0]])

    def velocity(t):
        return (expm(a * t) @ np.array([0.0, n * n + 1]))[0]

    t = brentq(velocity, 2 / n, 4 / n)
    assert numbers_match(velocity(t), 0, rtol=0, atol=1e-9)
    return t
