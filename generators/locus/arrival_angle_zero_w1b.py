"""Arrival angle at a complex open-loop zero.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus arrival angle",
    "family": "arrival-angle-degrees-w1b",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "positive gain": "K > 0 root locus",
    "arrival angle": "angle of s - z0 for locus points s approaching z0",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For the positive gain root locus of $1+K\,\dfrac{s^2+4s+8}{s(s+4)}=0$, define "
        r"the arrival angle at the zero $z_0=-2+2j$ as the angle of $s-z_0$, measured "
        r"counterclockwise from the positive real axis in degrees in $(-180,180]$, for "
        r"locus points $s$ approaching $z_0$ as $K\to\infty$. Give the exact arrival "
        r"angle.",
        (2, 2, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    re, im, p = params
    z0 = -re + sp.I * im
    poles = [0, -p]
    psi = 180 - sp.deg(sp.arg(z0 - (-re - sp.I * im))) + sum(sp.deg(sp.arg(z0 - q)) for q in poles)
    while psi > 180:
        psi -= 360
    while psi <= -180:
        psi += 360
    return sp.nsimplify(psi)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, b, p = params
    z0 = complex(-a, b)
    num = np.poly([z0, z0.conjugate()]).real
    den = np.poly([0, -p])
    # Follow the locus at a very large gain: the root nearest z0 approaches it.
    k = 1e7
    roots = np.roots(np.polyadd(den, k * num))
    s = roots[np.argmin(abs(roots - z0))]
    angle = np.degrees(np.angle(s - z0))
    assert numbers_match(abs(s - z0), 0.0, atol=1e-3, rtol=0)
    return round(angle)
