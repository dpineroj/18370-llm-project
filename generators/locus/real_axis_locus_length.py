"""Total length of finite real-axis root-locus segments.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus real-axis segments",
    "family": "real-axis-locus-length",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"positive gain": "K > 0 root locus"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For the positive gain root locus of $1+K\,\dfrac{s+3}{s(s+1)(s+5)}=0$, consider the "
        r"parts of the real axis that belong to the locus between finite poles and zeros (exclude "
        r"any segment extending to minus infinity). Give their total length exactly.",
        ((3,), (0, 1, 5)),
    )


def solve_symbolic(params):
    import sympy as sp

    zeros, poles = params
    pts = sorted([-p for p in poles] + [-z for z in zeros], reverse=True)
    total = sp.Integer(0)
    for right, left in zip(pts, pts[1:], strict=False):
        mid = sp.Rational(right + left, 2)
        count = sum(1 for x in pts if x > mid)
        if count % 2 == 1:
            total += right - left
    return total


def solve_numeric(params):
    import numpy as np

    zeros, poles = params
    lo = min(-p for p in poles + zeros)
    grid = np.linspace(lo, 0, 800001)[1:-1]
    num = np.poly([-z for z in zeros])
    den = np.poly([-p for p in poles])
    # On the locus: K = -den/num must be positive for a real point.
    k = -np.polyval(den, grid) / np.polyval(num, grid)
    from verify._lib.answer import numbers_match

    length = float(np.mean(k > 0) * (0 - lo))
    assert numbers_match(length, round(length), atol=1e-3, rtol=0)
    return round(length)
