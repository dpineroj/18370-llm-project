"""Invariant set under viscous dissipation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Invariant set under viscous dissipation",
    "family": "invariant-rest",
    "axis_a": "A4",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {
    "unforced": "No applied force after release.",
    "remain zero": "The condition must hold for the whole trajectory.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"An unforced unit mass obeys $\\ddot x+{n}\\dot x+{n + 2}x=0$ in normalized "
        f"units. Its mechanical energy satisfies $\\dot E=-{n}\\dot x^2$. Explain why "
        f"examining instants with zero energy derivative alone is insufficient. For "
        f"the derivative to remain zero for all future time, what must the initial "
        f"displacement be? Justify using the equation of motion and end with its "
        f"exact value.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # Zero dissipation forever imposes v=0 and v'=0. Then k*x=0.
    x = sp.Symbol("x")
    return sp.solve((n + 2) * x, x)[0]


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    a = np.array([[0.0, 1], [-n - 2, -n]])
    v = (expm(a * 0.01) @ np.array([1.0, 0.0]))[1]
    assert not numbers_match(v, 0, rtol=0, atol=1e-10)
    # By linearity the only displacement with zero speed at this time is zero.
    return 0
