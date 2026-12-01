"""Damping ratio that gives a stated peak overshoot (verbal specification).

Conventions: config/conventions.md.

For a standard underdamped second-order step response (no zeros, unit DC gain) the percent
overshoot is 100 exp(-pi zeta / sqrt(1 - zeta^2)); inverting it gives
zeta = -ln(M)/sqrt(pi^2 + ln(M)^2) with M = PO/100.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Transient specifications",
    "family": "overshoot-to-damping-ratio",
    "axis_a": "A3",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D4",
    "sig_figs": 4,
}
CONVENTIONS = {
    "standard second-order": "standard second-order",
    "4 significant figures": "4 significant figures",
}


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    return abs(scaled - math.floor(scaled) - 0.5) >= margin and "e" not in f"{value:.{sig}g}"


def _zeta(po):
    import math

    m = po / 100
    return -math.log(m) / math.sqrt(math.pi**2 + math.log(m) ** 2)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        po = rng.choice([2, 3, 4, 6, 7, 8, 9, 12, 15, 18, 20, 22, 25, 30, 35])
        if _rounding_safe(_zeta(po)):
            break
    prompt = (
        "A designer wants a closed loop that behaves as a standard second-order system "
        "(two complex poles, no zeros, unit DC gain) and whose unit step response overshoots "
        f"its final value by exactly {po} percent. What damping ratio $\\zeta$ must the "
        "closed-loop poles have? Give $\\zeta$ to 4 significant figures."
    )
    return prompt, po


def solve_symbolic(po):
    import sympy as sp

    m = sp.log(sp.Rational(po, 100))
    return -m / sp.sqrt(sp.pi**2 + m**2)


def solve_numeric(po):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    # Independent route: simulate-free closed form of the peak, y_max - 1 = exp(-zeta wd tp ...),
    # computed from the exact step response at its first peak t = pi/wd, then solved for zeta.
    def overshoot(zeta):
        wd = np.sqrt(1 - zeta**2)
        t = np.pi / wd
        y = 1 - np.exp(-zeta * t) * (np.cos(wd * t) + zeta / wd * np.sin(wd * t))
        return 100 * (y - 1)

    zeta = brentq(lambda z: overshoot(z) - po, 1e-6, 1 - 1e-9, xtol=1e-15)
    assert numbers_match(overshoot(zeta), po, rtol=1e-12, atol=0)
    return zeta
