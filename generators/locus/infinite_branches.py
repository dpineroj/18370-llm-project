"""Counting unbounded root-locus branches. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Counting unbounded root-locus branches",
    "family": "infinite-branches",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"positive gain": "Follow gain from zero to positive infinity."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A unity negative feedback loop has {n + 2} finite open-loop poles and "
        f"{n} finite open-loop zeros counting multiplicities, with no "
        "cancellations. Along the positive gain root locus, give the number of "
        "branches that escape to infinity as one integer.",
        n,
    )


def solve_symbolic(n):
    return (n + 2) - n


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    s = sp.Symbol("s")
    poly = sp.Poly((s + 1) ** (n + 2) + 10**12 * (s + 2) ** n, s)
    roots = np.roots([float(k) for k in poly.all_coeffs()])
    far = sum(abs(roots) > 1000)
    assert close(len(roots), n + 2)
    return int(far)
