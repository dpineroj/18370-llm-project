"""Eliminating motor current in a speed servo. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Eliminating motor current in a speed servo",
    "family": "motor-constraint",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"negligible inductance": "The electrical balance is algebraic."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized motor speed servo has negligible inductance. With speed "
        f"$v$, current $i$ and command $r$, the balances are $2i+{n}v=r-v$ and "
        "$\\dot v=i-2v$. Give the exact expression for $\\dot v$ in terms of $r$ "
        "and $v$ only.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    r, v = sp.symbols("r v")
    return (r - (n + 5) * v) / 2


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    r, v = sp.symbols("r v")
    M = np.array([[2.0, 0], [-1, 1]])
    gains = np.linalg.solve(M, [[1, -1 - n], [0, -2]])[1]
    assert close(np.linalg.det(M), 2)
    return sum(sp.Rational(x) * y for x, y in zip(gains, (r, v), strict=True))
