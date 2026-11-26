"""Admissible Lyapunov certificate weights. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Admissible Lyapunov certificate weights",
    "family": "lyapunov-weight",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"negative definite": "Strictly negative at every nonzero state."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized autonomous closed loop has state equations $\\dot x=-x+2y$, "
        "$\\dot y=-y$. Test the candidate $V=x^2+k y^2$. For which positive "
        f"integers $k$ through {n}, inclusive, is $\\dot V$ negative definite? "
        "Give the integer set in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(2, n + 1))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    A = np.array([[-1.0, 2], [0, -1]])
    valid = []
    for k in range(1, n + 1):
        P = np.diag([1, k])
        largest = max(np.linalg.eigvalsh(A.T @ P + P @ A))
        if largest < 0 and not close(largest, 0):
            valid.append(k)
    return sp.FiniteSet(*valid)
