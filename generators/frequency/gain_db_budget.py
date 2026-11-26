"""Gain-change budget from a measured loop magnitude. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Gain-change budget from a measured loop magnitude",
    "family": "gain-db-budget",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"dB": "Magnitude means twenty times the base-ten logarithm."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A feedback loop has exactly one phase crossing at minus 180 degrees, "
        f"where its magnitude is minus {2 * n} dB. A gain adjustment adds an "
        "integer number $m$ of dB uniformly at every frequency. Require at least "
        f"{n} dB of gain margin after the change. Give the set of admissible "
        f"integers from zero through {2 * n} inclusive in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(n + 1))


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    ks = []
    for m in range(2 * n + 1):
        remaining = 1 / (10 ** (-2 * n / 20) * 10 ** (m / 20))
        bound = 10 ** (n / 20)
        if remaining > bound or close(remaining, bound):
            ks.append(m)
    return sp.FiniteSet(*ks)
