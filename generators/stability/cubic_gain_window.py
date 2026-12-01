"""Exact stabilizing gain window of a cubic characteristic polynomial.

Conventions: config/conventions.md.

Characteristic polynomial s^3 + a s^2 + (b + K) s + (c K - d) with K entering two coefficients.
Routh-Hurwitz: c K - d > 0 gives the lower bound, a(b + K) > c K - d gives the upper bound
(seeds keep c > a so the upper bound is finite). Stability means every root has negative real
part.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Routh-Hurwitz gain window",
    "family": "cubic-two-coefficient-gain-window",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"every root has negative real part": "every root has negative real part"}


def _window(a, b, c, d):
    lo = Fraction(d, c)
    hi = Fraction(a * b + d, c - a)
    return lo, hi


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a = rng.randint(2, 6)
        c = rng.randint(a + 1, a + 6)
        b = rng.randint(1, 8)
        d = rng.randint(1, 12)
        lo, hi = _window(a, b, c, d)
        if hi - lo >= Fraction(1, 2) and (lo.denominator > 1 or hi.denominator > 1):
            break
    prompt = (
        "A closed loop with gain $K$ has characteristic polynomial\n"
        "$$\n"
        f"s^{{3}}+{a}s^{{2}}+({b}+K)s+({c}K-{d})\n"
        "$$\n"
        "It is called stable when every root has negative real part. The set of real $K$ "
        "giving a stable closed loop is an open interval $(K_{1},K_{2})$. Give the exact "
        "ordered pair $(K_{1},K_{2})$."
    )
    return prompt, (a, b, c, d)


def solve_symbolic(params):
    import sympy as sp

    a, b, c, d = params
    k = sp.Symbol("K", real=True)
    conds = [sp.Integer(a) > 0, k * c - d > 0, a * (b + k) - (c * k - d) > 0]
    region = sp.S.Reals
    for cond in conds[1:]:
        region = region.intersect(sp.solve_univariate_inequality(cond, k, relational=False))
    assert isinstance(region, sp.Interval)
    return (region.start, region.end)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b, c, d = params

    def abscissa(k):
        return float(np.max(np.roots([1.0, a, b + k, c * k - d]).real))

    # Independent route: scan for the stable run, then bisect each boundary.
    grid = np.linspace(-50.0, 200.0, 25001)
    stable = np.array([abscissa(k) < 0 for k in grid])
    idx = np.nonzero(stable)[0]
    assert len(idx) and np.all(np.diff(idx) == 1)
    lo = brentq(abscissa, grid[idx[0] - 1], grid[idx[0]], xtol=1e-14)
    hi = brentq(abscissa, grid[idx[-1]], grid[idx[-1] + 1], xtol=1e-14)
    assert numbers_match(abscissa((lo + hi) / 2) < 0, True, rtol=0, atol=0)
    return (lo, hi)
