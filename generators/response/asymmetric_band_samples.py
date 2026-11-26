"""Asymmetric settling-band membership. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Asymmetric settling-band membership",
    "family": "asymmetric-band-samples",
    "axis_a": "A3",
    "axis_b": "B4",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "signed final value": "The bounds are sorted after multiplying by the signed final value."
}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A position regulator has signed final value $-{10 * n}$ mm. Its "
        "specified band is the closed interval whose endpoints are 90 and 105 "
        "percent of that signed final value, sorted after multiplication. At "
        "indices 0 through 5 respectively the recorded positions in mm are "
        f"$-{10 * n + 4},-{10 * n + 3},-{10 * n},-{9 * n},-{9 * n - 1},-{10 * n + 1}$. Give the "
        "integer set of indices whose samples lie inside the band; both "
        "endpoints count.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    lo = sp.Rational(-105 * 10 * n, 100)
    hi = -9 * n
    values = [-10 * n - 4, -10 * n - 3, -10 * n, -9 * n, -9 * n + 1, -10 * n - 1]
    return sp.FiniteSet(*(i for i, v in enumerate(values) if lo <= v <= hi))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    values = np.array([-10 * n - 4, -10 * n - 3, -10 * n, -9 * n, -9 * n + 1, -10 * n - 1])
    ratios = values / (-10 * n)
    idx = [
        i
        for i, v in enumerate(ratios)
        if (v > 0.9 or close(v, 0.9)) and (v < 1.05 or close(v, 1.05))
    ]
    return sp.FiniteSet(*idx)
