"""Gain window meeting a ramp-error bound while keeping a type-1 loop stable.

Conventions: config/conventions.md.

L(s) = K/(s(s+a)(s+b)) in unity negative feedback. The steady-state error to a unit ramp is
ab/K, so ab/K <= E gives K >= ab/E; Routh gives K < ab(a+b). The admissible set is
[ab/E, ab(a+b)).
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Steady-state error and stability trade-off",
    "family": "ramp-error-stability-gain-window",
    "axis_a": "A3",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "unity negative feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a, b = sorted(rng.sample([1, 2, 3, 4, 5], 2))
        e = Fraction(rng.choice(["0.05", "0.1", "0.2", "0.25", "0.4", "0.5"]))
        lo, hi = a * b / e, a * b * (a + b)
        if lo < hi and lo.denominator == 1:
            break
    prompt = (
        f"The loop transfer function $L(s)=\\dfrac{{K}}{{s(s+{a})(s+{b})}}$, with $K>0$, is used "
        "in unity negative feedback. Two requirements must both hold: the closed loop must be "
        "stable (every closed-loop pole with negative real part), and the steady-state error to "
        f"a unit ramp reference must be at most {format(float(e), 'g')}. The gains meeting both "
        "requirements are exactly those with $K_{1}\\leq K<K_{2}$. Give the exact ordered pair "
        "$(K_{1},K_{2})$."
    )
    return prompt, (a, b, str(e))


def solve_symbolic(params):
    import sympy as sp

    a, b, e = params[0], params[1], sp.Rational(params[2])
    k = sp.Symbol("K", positive=True)
    s = sp.Symbol("s")
    ess = sp.limit(s * (1 / (1 + k / (s * (s + a) * (s + b)))) / s**2, s, 0)
    error_ok = sp.solve_univariate_inequality(ess <= e, k, relational=False)
    poly = sp.Poly(s * (s + a) * (s + b) + k, s).all_coeffs()
    stable = sp.solve_univariate_inequality(poly[1] * poly[2] - poly[0] * poly[3] > 0, k,
                                            relational=False)
    region = error_ok.intersect(stable).intersect(sp.Interval.open(0, sp.oo))
    assert isinstance(region, sp.Interval) and not region.left_open and region.right_open
    return (region.start, region.end)


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b, e = params[0], params[1], float(sp.Rational(params[2]))
    # Independent route: numeric ramp error from the error transfer function at small s, and
    # the stability boundary from closed-loop roots.
    def ess(k):
        # E/R = s(s+a)(s+b)/(s(s+a)(s+b) + K); for R = 1/s^2, s E(s) = [(s+a)(s+b)]/[...] at s=0.
        open_den = np.poly([0.0, -a, -b])
        reduced, rem = np.polydiv(open_den, [1.0, 0.0])
        assert numbers_match(float(np.max(np.abs(rem))), 0.0, rtol=0, atol=1e-12)
        return float(np.polyval(reduced, 0.0) / np.polyval(np.polyadd(open_den, [k]), 0.0))

    def abscissa(k):
        return float(np.max(np.roots([1.0, a + b, a * b, k]).real))

    lo = brentq(lambda k: ess(k) - e, 1e-3, 1e5, xtol=1e-12)
    hi = brentq(abscissa, 1e-3, 1e5, xtol=1e-12)
    assert numbers_match(ess(lo * 1.001) < e, True, rtol=0, atol=0)
    return (lo, hi)
