"""Parameter interval for which a companion-form state matrix is Hurwitz.

Conventions: config/conventions.md.

xdot = Ax with A in companion form whose last row is [-k, -m, -(n - k)]. Characteristic
polynomial s^3 + (n - k) s^2 + m s + k; Routh: k > 0, n - k > 0, m (n - k) > k, so
0 < k < m n/(m + 1).
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Stability of a state matrix with a parameter",
    "family": "companion-matrix-parameter-interval",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"asymptotically stable": "asymptotically stable"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        m, n = rng.randint(1, 6), rng.randint(2, 9)
        hi = Fraction(m * n, m + 1)
        if hi.denominator > 1:
            break
    prompt = (
        "The autonomous system $\\dot x_{1}=x_{2}$, $\\dot x_{2}=x_{3}$, "
        f"$\\dot x_{{3}}=-k\\,x_{{1}}-{m if m > 1 else ''}x_{{2}}-({n}-k)\\,x_{{3}}$ depends on a "
        "real parameter $k$. The origin is asymptotically stable exactly for $k$ in an open "
        "interval $(k_{1},k_{2})$. Give the exact ordered pair $(k_{1},k_{2})$."
    )
    return prompt, (m, n)


def solve_symbolic(params):
    import sympy as sp

    m, n = params
    k = sp.Symbol("k", real=True)
    a = sp.Matrix([[0, 1, 0], [0, 0, 1], [-k, -m, -(n - k)]])
    s = sp.Symbol("s")
    c = sp.Poly(a.charpoly(s).as_expr(), s).all_coeffs()
    region = sp.S.Reals
    for cond in (c[3] > 0, c[1] > 0, c[1] * c[2] - c[3] > 0):
        region = region.intersect(sp.solve_univariate_inequality(cond, k, relational=False))
    assert isinstance(region, sp.Interval)
    return (region.start, region.end)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    m, n = params

    def abscissa(k):
        a = np.array([[0, 1, 0], [0, 0, 1], [-k, -m, -(n - k)]], dtype=float)
        return float(np.max(np.linalg.eigvals(a).real))

    grid = np.linspace(-5.0, n + 5.0, 20001)
    idx = np.nonzero([abscissa(k) < 0 for k in grid])[0]
    assert len(idx) and np.all(np.diff(idx) == 1)
    lo = brentq(abscissa, grid[idx[0] - 1], grid[idx[0]], xtol=1e-14)
    hi = brentq(abscissa, grid[idx[-1]], grid[idx[-1] + 1], xtol=1e-14)
    assert numbers_match(lo, 0.0, rtol=0, atol=1e-9)
    return (0, hi)
