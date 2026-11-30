"""Departure angle from a complex open-loop pole.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus departure angle",
    "family": "departure-angle-degrees-w1b",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "positive gain": "K > 0 root locus",
    "departure angle": "angle of s - p0 for locus points s leaving p0",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For the positive gain root locus of $1+\dfrac{K}{s(s^2+2s+2)}=0$, define the "
        r"departure angle at the pole $p_0=-1+j$ as the angle of $s-p_0$, measured "
        r"counterclockwise from the positive real axis in degrees in $(-180,180]$, for "
        r"locus points $s$ leaving $p_0$ as $K$ increases from zero. Give the exact "
        r"departure angle.",
        (1, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    re, im = params
    p0 = -re + sp.I * im
    others = [0, -re - sp.I * im]
    theta = 180 - sum(sp.deg(sp.arg(p0 - q)) for q in others)
    while theta > 180:
        theta -= 360
    while theta <= -180:
        theta += 360
    return sp.nsimplify(theta)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, b = params
    p0 = complex(-a, b)
    den = np.poly([0, p0, p0.conjugate()]).real
    roots = np.roots(np.polyadd(den, [0, 0, 0, 1e-9]))
    s = roots[np.argmin(abs(roots - p0))]
    angle = np.degrees(np.angle(s - p0))
    assert numbers_match(abs(s - p0), 0.0, atol=1e-2, rtol=0)
    return round(angle)
