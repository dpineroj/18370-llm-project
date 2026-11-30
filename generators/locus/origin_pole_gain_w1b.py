"""Gain at which a nonminimum-phase loop has a closed-loop pole at the origin.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus with a right-half-plane zero",
    "family": "origin-crossing-gain-w1b",
    "axis_a": "A5",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"positive gain": "K > 0", "unity negative feedback": "1 + L(s) = 0"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A unity negative feedback loop has $L(s)=\dfrac{K(s-1)}{(s+2)(s+3)}$ with "
        r"positive gain $K$. Choose $K$ so that a closed-loop pole lies exactly at "
        r"$s=0$. Give the exact $K$.",
        (1, 2, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    z, a, b = params
    k = sp.Symbol("k")
    return sp.solve(sp.Eq(a * b + k * (-z), 0), k)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    z, a, b = params

    def const(k):
        return np.polyval(np.polyadd(np.poly([-a, -b]), k * np.array([1, -z])), 0.0)

    k = brentq(const, 0.1, 100, xtol=1e-14)
    assert numbers_match(const(k), 0.0, atol=1e-10, rtol=0)
    return round(k, 9)
