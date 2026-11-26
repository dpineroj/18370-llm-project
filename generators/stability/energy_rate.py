"""Closed-loop energy dissipation law. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Closed-loop energy dissipation law",
    "family": "energy-rate",
    "axis_a": "A4",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"unforced": "No external load or reference power."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "An unforced normalized mass obeys $\\ddot x=u$ and the servo applies "
        f"$u=-{n}x-2\\dot x$. Write $v=\\dot x$ and use $V=(v^2+{n}x^2)/2$. Give "
        "the exact expression for $\\dot V$ in terms of $x,v$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    x, v = sp.symbols("x v")
    V = (v * v + n * x * x) / 2
    return sp.expand(sp.diff(V, x) * v + sp.diff(V, v) * (-n * x - 2 * v))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    v = sp.Symbol("v")
    A = np.array([[0, 1], [-n, -2]])
    P = np.diag([n, 1]) / 2
    Q = A.T @ P + P @ A
    assert close(np.linalg.norm(Q[0]), 0)
    return round(Q[1, 1]) * v**2
