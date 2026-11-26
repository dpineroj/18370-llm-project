"""Branch location with reciprocal gain calibration. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Branch location with reciprocal gain calibration",
    "family": "inverse-gain-branch",
    "axis_a": "A5",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"finite dial": "The panel value is the reciprocal of the actual loop gain."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized unity negative feedback servo has $L(s)=(s+2)/(s+{n})$. "
        "An external multiplier $K$ scales this entire loop. The finite dial $d$ "
        "sets $K=1/d$; integer settings $-4\\leq d\\leq4$ are allowed except zero. "
        "Exclude settings at which the characteristic polynomial loses degree. "
        "For which settings is the finite pole on the root locus strictly to "
        f"the left of $s=-{n}$? Give the integer set in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(-4, -3, -2)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    valid = []
    for d in range(-4, 5):
        if d == 0:
            continue
        k = 1 / d
        poly = np.array([1 + k, n + 2 * k])
        if close(poly[0], 0):
            continue
        if max(np.roots(poly).real) < -n:
            valid.append(d)
    return sp.FiniteSet(*valid)
