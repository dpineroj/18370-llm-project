"""Real-axis breakaway point of a root locus with a zero, to 4 significant figures.

Conventions: config/conventions.md. Pilot style L/P (exact cubic, stated precision).
"""

META = {
    "target_section": "q3",
    "topic": "Root locus breakaway point",
    "family": "breakaway-precision",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "positive gain": "K > 0 root locus",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "For the positive gain root locus of $1+K\\,\\dfrac{s+3}{s(s+1)(s+5)}=0$ "
        "with $K>0$, two branches start at $s=0$ and $s=-1$, meet on the real axis "
        "between them, and break away into the complex plane. Give the breakaway "
        "point to 4 significant figures.",
        (3, 1, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p1, p2 = params
    s = sp.Symbol("s")
    gain = -s * (s + p1) * (s + p2) / (s + z)
    crit = sp.Poly(sp.numer(sp.together(sp.diff(gain, s))), s)
    pts = [r for r in crit.nroots(n=30) if r.is_real and -p1 < r < 0]
    assert len(pts) == 1
    return pts[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    z, p1, p2 = params
    # Independent route: K(x) = -N(x)/(x+z) with N = x(x+p1)(x+p2); on (-p1, 0) the
    # breakaway point is the zero of dK/dx, i.e. of N'(x)(x+z) - N(x) (numpy polynomials).
    n = np.poly([0, -p1, -p2])
    crit = np.polysub(np.polymul(np.polyder(n), [1, z]), np.concatenate([[0], n]))
    x = brentq(lambda v: np.polyval(crit, v), -p1 + 1e-9, -1e-9, xtol=1e-15)
    k = -np.polyval(n, x) / (x + z)
    roots = np.roots(np.polyadd(n, [0, 0, k, k * z]))
    assert k > 0 and numbers_match(min(abs(roots - x)), 0.0, atol=1e-4, rtol=0)
    return x
