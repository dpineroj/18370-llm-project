"""Exact hold input weight. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Exact hold input weight",
    "family": "held-input-weight",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"held constant": "Rectangular zero-order hold."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized tank level satisfies $\\dot x=-{n}x+u$ with time in seconds. "
        f"The command is held constant over each sampling interval of length $T>0$ "
        f"seconds. For arbitrary initial level write the exact coefficient "
        f"multiplying the current command in the one-step update as a function of "
        f"$T$. Give a single expression; exponentials allowed.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    T = sp.Symbol("T", positive=True)
    return (1 - sp.exp(-n * T)) / n


def solve_numeric(n):
    from fractions import Fraction

    import numpy as np
    import sympy as sp
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    T = sp.Symbol("T", positive=True)
    # Identify the two response weights by augmented state propagation.
    h = np.array([0.0, 1 / n])
    values = [expm(np.array([[-n, 1], [0, 0]]) * t)[0, 1] for t in h]
    coef = np.linalg.solve(np.column_stack([np.ones(2), np.exp(-n * h)]), values)
    a, b = [Fraction(float(v)).limit_denominator(100) for v in coef]
    assert all(
        numbers_match(float(w), v, atol=1e-9, rtol=0) for w, v in zip((a, b), coef, strict=True)
    )
    return sp.Rational(a) + sp.Rational(b) * sp.exp(-n * T)
