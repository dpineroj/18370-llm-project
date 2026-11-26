"""Admissible regulator designs under a braking energy limit. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Admissible regulator designs under a braking energy limit",
    "family": "braking-budget",
    "axis_a": "A8",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"inclusive": "Equality at the energy limit is allowed."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized flywheel obeys $\\dot v=u$ and starts at $v(0)=2$. Design a "
        f"velocity regulator $u=-k v$ with integer $0\\leq k\\leq {n}$. It must "
        "bring speed asymptotically to zero and satisfy the inclusive energy "
        f"limit $\\int_0^\\infty u(t)^2\\,dt\\leq {2 * n - 2}$. Give all admissible "
        "integer gains in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(1, n))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.integrate import quad

    ans = []
    for k in range(n + 1):
        if k == 0:
            continue  # An undriven flywheel retains its initial speed.
        effort = quad(lambda t, k=k: (2 * k * np.exp(-k * t)) ** 2, 0, np.inf)[0]
        bound = 2 * n - 2
        if effort < bound or close(effort, bound):
            ans.append(k)
    return sp.FiniteSet(*ans)
