"""Closed-loop stability under periodic missing commands. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Closed-loop stability under periodic missing commands",
    "family": "packet-burst",
    "axis_a": "A9",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"lost packets": "The actuator applies zero on each loss."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A scalar sampled plant follows $x[k+1]=2x[k]+u[k]$. On reception the "
        f"controller sets $u[k]=-(2-1/{2**n})x[k]$. For lost packets the "
        "actuator applies zero. Each repeated cycle consists of one reception "
        f"followed by $m$ losses. For which integers $0\\leq m\\leq {n + 1}$ do all "
        "states tend to zero as time advances? Give the integer set in "
        "increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(n))


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    allowed = []
    for m in range(n + 2):
        x = 1.0
        u = -(2 - 2.0 ** (-n)) * x
        x = 2 * x + u
        for _ in range(m):
            x = 2 * x
        if abs(x) < 1 and not close(abs(x), 1):
            allowed.append(m)
    return sp.FiniteSet(*allowed)
