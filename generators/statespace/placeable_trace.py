"""Pole-sum feasibility with structured state feedback. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Pole-sum feasibility with structured state feedback",
    "family": "placeable-trace",
    "axis_a": "A7",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"strict": "Equality at the decay requirement is excluded."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized two-state plant has $\\dot x_1=-x_1$, $\\dot x_2=-2x_2+u$. "
        "The feedback hardware permits $u=-k x_2$ for integer $k$ from zero "
        f"through {n}, inclusive. For which settings is the sum of the real "
        "parts of the two closed-loop poles strictly below $-5$? Give the "
        "integer set in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(3, n + 1))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    ans = []
    for k in range(n + 1):
        eig = np.linalg.eigvals(np.diag([-1.0, -2 - k]))
        total = sum(eig.real)
        assert close(total, round(total))
        if round(total) < -5:
            ans.append(k)
    return sp.FiniteSet(*ans)
