"""Reachable plane equation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Reachable plane equation",
    "family": "reachable-plane",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"zero state": "Reachability is from the origin."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized three-state control model starts at the zero state and "
        f"obeys $\\dot x_1=u$, $\\dot x_2=x_1$, $\\dot x_3={n}x_1+2u$. For every "
        "reachable endpoint give $x_3$ as an exact expression in $x_1,x_2$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    x, y = sp.symbols("x_1 x_2")
    return 2 * x + n * y


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    x, y = sp.symbols("x_1 x_2")
    A = np.array([[0, 0, 0], [1, 0, 0], [n, 0, 0]])
    b = np.array([1, 0, 2])
    reach = np.column_stack((b, A @ b))
    coeff = np.linalg.solve(reach[:2].T, reach[2])
    assert close(np.linalg.matrix_rank(reach), 2)
    return round(coeff[0]) * x + round(coeff[1]) * y
