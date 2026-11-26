"""Trajectory feedforward for a damped servo. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Trajectory feedforward for a damped servo",
    "family": "inverse-dynamics",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"exact tracking": "Evaluate on the desired trajectory."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized stage obeys $2\\ddot x+{n}\\dot x+x=u$. Its stabilizing "
        "feedback contributes zero command at zero tracking error and zero "
        "velocity error. Design a feedforward command for exact tracking of "
        "$x_d(t)=t^2$ with matching initial state. Give the exact feedforward "
        "input as a polynomial in $t$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t")
    return t * t + 2 * n * t + 4


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    t = sp.Symbol("t")
    times = np.arange(3.0)
    h = 0.25
    force = []
    for q in times:
        left, mid, right = (q - h) ** 2, q * q, (q + h) ** 2
        force.append(2 * (right - 2 * mid + left) / h**2 + n * (right - left) / (2 * h) + mid)
    coef = np.polyfit(times, force, 2)
    assert all(close(v, round(v)) for v in coef)
    return sum(round(v) * t ** (2 - i) for i, v in enumerate(coef))
