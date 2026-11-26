"""Stability under periodic controller switching. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Stability under periodic controller switching",
    "family": "switching-claim",
    "axis_a": "A4",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"one second": "Each of the two closed-loop flows acts for a full second."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized servo alternates between two closed-loop matrices, each "
        f"for one second, forever. Mode 1 has rows $(-1,{n})$ and $(0,-1)$; mode "
        f"2 has rows $(-1,0)$ and $({n},-1)$. Start with mode 1. True or false: "
        "this periodic system is asymptotically stable because each mode has "
        "both poles at minus one. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # The unscaled period matrix has determinant one and trace 2+n^2.
    mu = (2 + n * n + sp.sqrt((2 + n * n) ** 2 - 4)) / (2 * sp.exp(2))
    return bool(mu < 1)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    A = np.array([[-1.0, n], [0, -1]])
    M = expm(A.T) @ expm(A)
    assert close(np.linalg.det(M), np.exp(-4))
    return bool(max(abs(np.linalg.eigvals(M))) < 1)
