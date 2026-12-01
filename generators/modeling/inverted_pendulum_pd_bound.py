"""Smallest proportional gain that stabilizes a linearized inverted pendulum under PD torque.

Conventions: config/conventions.md.

m l^2 theta'' = m g l theta - k_p theta - k_d theta' (small angles, theta from upright). With
k_d > 0 the closed loop is stable iff k_p > m g l; the answer is the infimum m g l.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Stabilizing an inverted pendulum",
    "family": "inverted-pendulum-pd-stiffness-bound",
    "axis_a": "A1",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"small angles": "small angles", "g=9.8": "g=9.8"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    m = Fraction(rng.choice(["0.2", "0.5", "1", "1.5", "2"]))
    ell = Fraction(rng.choice(["0.3", "0.5", "0.8", "1", "1.2"]))
    kd = rng.choice([1, 2, 3])
    f = lambda x: format(float(x), "g")  # noqa: E731
    prompt = (
        f"A point mass $m={f(m)}$ kg on a massless rod of length $\\ell={f(ell)}$ m pivots about "
        "a fixed point and is balanced upright by a motor torque $\\tau=-k_{p}\\theta-k_{d}\\dot"
        f"\\theta$ with $k_{{d}}={kd}$ N m s/rad, where $\\theta$ is the angle from upright. Use "
        "small angles and $g=9.8\\,\\mathrm{m/s^{2}}$. The linearized closed loop is "
        "asymptotically stable "
        "exactly when $k_{p}$ exceeds a threshold. Find that threshold in N m/rad as an exact "
        "number."
    )
    return prompt, (str(m), str(ell), kd)


def solve_symbolic(params):
    import sympy as sp

    m, ell, kd = sp.Rational(params[0]), sp.Rational(params[1]), params[2]
    g = sp.Rational(49, 5)
    kp = sp.Symbol("k_p", real=True)
    s = sp.Symbol("s")
    coeffs = sp.Poly(m * ell**2 * s**2 + kd * s + (kp - m * g * ell), s).all_coeffs()
    # Second order: stable iff every coefficient is positive.
    region = sp.S.Reals
    for c in coeffs:
        if not c.has(kp):
            assert c > 0
            continue
        region = region.intersect(sp.solve_univariate_inequality(c > 0, kp, relational=False))
    assert isinstance(region, sp.Interval) and region.left_open and region.end == sp.oo
    return region.start


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    m, ell, kd = float(Fraction(params[0])), float(Fraction(params[1])), params[2]
    g = 9.8

    def abscissa(kp):
        return float(np.max(np.roots([m * ell * ell, kd, kp - m * g * ell]).real))

    kp = brentq(abscissa, 0.0, 1e3, xtol=1e-14)
    assert numbers_match(abscissa(kp * 1.01) < 0, True, rtol=0, atol=0)
    return kp
