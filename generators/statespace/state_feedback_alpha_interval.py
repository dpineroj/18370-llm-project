"""Interval of a state-feedback gain that stabilizes an unstable two-state plant (u = -Kx).

Conventions: config/conventions.md (continuous time xdot = Ax + Bu; state feedback u = -Kx;
stability means both eigenvalues of A - BK have negative real part).

A = [[a11, a12], [a21, a22]] with a11 > 0, B = [0, 1]^T, K = [k1, alpha]. Then
A - BK = [[a11, a12], [a21 - k1, a22 - alpha]]; stability needs trace < 0 (alpha > a11 + a22)
and det > 0 (alpha < a22 - a12 (a21 - k1)/a11), an interval (alpha_lo, alpha_hi).

Slip guards applied in render(seed): the interval is nonempty with width at least 0.5; the
endpoint pair differs from the slips (using A + BK, or a21 + k1); endpoints are non-integers
or at least one of them is.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Stabilizing state-feedback gain interval",
    "family": "state-feedback-alpha-interval",
    "axis_a": "A7",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "$u=-Kx$": "$u=-Kx$",
    "both eigenvalues of $A-BK$ have negative real part": (
        "both eigenvalues of $A-BK$ have negative real part"
    ),
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _interval(a11, a12, a21, a22, k1, sign=1, ksign=1):
    lo = sign * (a11 + a22)
    hi = sign * (a22 - a12 * (a21 - ksign * k1) / a11)
    return lo, hi


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a11 = Fraction(rng.choice(["1", "2", "3", "0.5"]))
        a12 = Fraction(rng.choice(["-2", "-1", "1", "3", "-3"]))
        a21 = Fraction(rng.choice(["-4", "-1", "2", "5"]))
        a22 = Fraction(rng.choice(["-3", "-1", "1", "2"]))
        k1 = Fraction(rng.choice(["-2", "1", "3", "6", "-5"]))
        lo, hi = _interval(a11, a12, a21, a22, k1)
        if hi - lo < Fraction(1, 2):
            continue
        slips = [_interval(a11, a12, a21, a22, k1, sign=-1),
                 _interval(a11, a12, a21, a22, k1, ksign=-1)]
        if any(s == (lo, hi) for s in slips):
            continue
        if lo.denominator == 1 and hi.denominator == 1:
            continue
        break
    def term(coef, var, first=False):
        coef = Fraction(coef)
        mag = "" if abs(coef) == 1 else _dec(abs(coef))
        if first:
            return ("-" if coef < 0 else "") + mag + var
        return ("-" if coef < 0 else "+") + mag + var

    prompt = (
        "A two-state plant with state $x=(x_{1},x_{2})$ and input $u$ obeys\n"
        "$$\n"
        f"\\dot x_{{1}}={term(a11, 'x_{1}', True)}{term(a12, 'x_{2}')},\\qquad "
        f"\\dot x_{{2}}={term(a21, 'x_{1}', True)}{term(a22, 'x_{2}')}+u\n"
        "$$\n"
        "so $\\dot x=Ax+Bu$ with $B=(0,1)^{T}$. It is controlled by state feedback $u=-Kx$ "
        f"with $K=({_dec(k1)},\\alpha)$, that is $u={term(-k1, 'x_{1}', True)}-\\alpha x_{{2}}$, "
        "where "
        "$\\alpha$ is real. The closed loop is stable when both eigenvalues of $A-BK$ have "
        "negative real part. The set of $\\alpha$ giving a stable closed loop is an open "
        "interval $(\\alpha_{1},\\alpha_{2})$. Give the exact ordered pair "
        "$(\\alpha_{1},\\alpha_{2})$."
    )
    return prompt, tuple(str(v) for v in (a11, a12, a21, a22, k1))


def solve_symbolic(params):
    import sympy as sp

    a11, a12, a21, a22, k1 = (sp.Rational(v) for v in params)
    al = sp.Symbol("alpha", real=True)
    acl = sp.Matrix([[a11, a12], [a21, a22]]) - sp.Matrix([[0], [1]]) * sp.Matrix([[k1, al]])
    region = sp.solve_univariate_inequality(acl.trace() < 0, al, relational=False).intersect(
        sp.solve_univariate_inequality(acl.det() > 0, al, relational=False))
    assert isinstance(region, sp.Interval) and region.left_open and region.right_open
    return (region.start, region.end)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a11, a12, a21, a22, k1 = (float(Fraction(v)) for v in params)

    def abscissa(alpha):
        acl = np.array([[a11, a12], [a21 - k1, a22 - alpha]])
        return float(np.max(np.linalg.eigvals(acl).real))

    # Independent route: scan alpha for the stable run, then bisect both of its boundaries.
    grid = np.linspace(-200.0, 200.0, 40001)
    stable = np.array([abscissa(x) < 0 for x in grid])
    idx = np.nonzero(stable)[0]
    assert len(idx) and np.all(np.diff(idx) == 1)
    lo = brentq(abscissa, grid[idx[0] - 1], grid[idx[0]], xtol=1e-14)
    hi = brentq(abscissa, grid[idx[-1]], grid[idx[-1] + 1], xtol=1e-14)
    assert numbers_match(abscissa((lo + hi) / 2) < 0, True, rtol=0, atol=0)
    return (lo, hi)
