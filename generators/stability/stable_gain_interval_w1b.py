"""Open interval of a gain giving a stable second-order loop.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Stability range of a parameter",
    "family": "stable-gain-interval-w1b",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {
    "asymptotically stable": "both roots in the open left half-plane",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A closed loop has characteristic polynomial $s^2+(k-1)s+(2-k)$ with real gain "
        r"$k$. The loop is asymptotically stable exactly for $k$ in an open interval "
        r"$(a,b)$. Report the ordered pair $(a,b)$ exactly.",
        (1, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    lo, hi = params
    k = sp.Symbol("k", real=True)
    lower = sp.solve(sp.Eq(k - lo, 0), k)[0]  # s-coefficient vanishes
    upper = sp.solve(sp.Eq(hi - k, 0), k)[0]  # constant term vanishes
    return sp.Tuple(lower, upper)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    lo, hi = params

    def abscissa(k):
        return max(np.roots([1, k - lo, hi - k]).real)

    a = brentq(abscissa, lo - 0.5, (lo + hi) / 2, xtol=1e-14)
    b = brentq(abscissa, (lo + hi) / 2, hi + 0.5, xtol=1e-14)
    assert abscissa((a + b) / 2) < 0 and numbers_match(abscissa(a), 0.0, atol=1e-7, rtol=0)
    return (round(a, 9), round(b, 9))
