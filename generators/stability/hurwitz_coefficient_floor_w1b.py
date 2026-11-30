"""Smallest cubic coefficient for asymptotic stability.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Routh-Hurwitz coefficient condition",
    "family": "hurwitz-coefficient-floor-w1b",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"asymptotically stable": "all roots in the open left half-plane"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A closed loop has characteristic polynomial $s^3+a s^2+4s+2$ with real "
        r"parameter $a>0$. Find the infimum of the values of $a$ for which the closed "
        r"loop is asymptotically stable. Give the exact value.",
        (4, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    c1, c0 = params
    a = sp.Symbol("a", positive=True)
    return sp.solve(sp.Eq(a * c1, c0), a)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    c1, c0 = params

    def abscissa(a):
        return max(np.roots([1, a, c1, c0]).real)

    edge = brentq(abscissa, 0.05, 5, xtol=1e-14)
    assert abscissa(edge * 1.01) < 0 and numbers_match(abscissa(edge), 0.0, atol=1e-7, rtol=0)
    return edge
