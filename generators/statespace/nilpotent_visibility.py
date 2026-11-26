"""Deadbeat error visibility at individual sample indices. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Deadbeat error visibility at individual sample indices",
    "family": "nilpotent-visibility",
    "axis_a": "A7",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"initial error": "Allow every real initial error independently."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A sampled observer has normalized estimation error $e[k+1]=F e[k]$ and "
        "reported residual $r[k]=c e[k]$. The rows of $F$ are "
        f"$(0,1,0),(0,0,{n}),(0,0,0)$ and $c=(0,1,-{n})$. A logger stamps "
        "$r[k]$ with integer time $j=k+1$. For which stamps $1\\leq j\\leq5$ is "
        "the logged residual guaranteed zero for every initial error? Give the "
        "integer set in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    F = sp.Matrix([[0, 1, 0], [0, 0, n], [0, 0, 0]])
    c = sp.Matrix([[0, 1, -n]])
    return sp.FiniteSet(*(j for j in range(1, 6) if c * F ** (j - 1) == sp.zeros(1, 3)))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    basis = np.eye(3)
    ans = []
    for j in range(1, 6):
        residual = basis[1] - n * basis[2]
        if close(np.linalg.norm(residual), 0):
            ans.append(j)
        basis = np.vstack((basis[1], n * basis[2], np.zeros(3)))
    return sp.FiniteSet(*ans)
