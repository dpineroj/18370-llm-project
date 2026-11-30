"""Gain placing a closed-loop pole at a given real point.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus magnitude condition",
    "family": "gain-for-real-pole-w1b",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"positive gain": "K > 0 root locus"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For the positive gain root locus of $1+\dfrac{K}{s(s+1)(s+5)}=0$, the real "
        r"point $s=-6$ lies on the locus. Give the exact value of $K$ that places a "
        r"closed-loop pole at $s=-6$.",
        (1, 5, -6),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, point = params
    s = sp.Symbol("s")
    return -(s * (s + a) * (s + b)).subs(s, point)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b, point = params
    den = np.poly([0, -a, -b])
    k = brentq(lambda g: np.polyval(den, point) + g, 0, 1e4, xtol=1e-12)
    roots = np.roots(np.polyadd(den, [0, 0, 0, k]))
    assert numbers_match(min(abs(roots - point)), 0.0, atol=1e-6, rtol=0)
    return round(k, 9)
