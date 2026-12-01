"""Gains of a type-1 second-order loop that keep the step overshoot within a bound.

Conventions: config/conventions.md.

L(s) = K/(s(s+a)) in unity negative feedback: closed loop s^2 + a s + K. For K <= a^2/4 the
response is not underdamped (no overshoot); otherwise zeta = a/(2 sqrt(K)) and the overshoot is
exp(-pi zeta/sqrt(1-zeta^2)). The bound PO <= M holds iff zeta >= zeta_M, i.e.
K <= a^2/(4 zeta_M^2). Answer: the supremum gain, to 4 significant figures.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Transient specification as a gain bound",
    "family": "overshoot-bound-gain-range",
    "axis_a": "A3",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {"unity negative feedback": "unity negative feedback",
               "4 significant figures": "4 significant figures"}


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    return abs(scaled - math.floor(scaled) - 0.5) >= margin and "e" not in f"{value:.{sig}g}"


def _kmax(a, po):
    import math

    m = math.log(po / 100)
    zeta = -m / math.sqrt(math.pi**2 + m * m)
    return a * a / (4 * zeta * zeta)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a = rng.choice([2, 3, 4, 5, 6, 8])
        po = rng.choice([5, 10, 15, 20, 25, 30])
        if _rounding_safe(_kmax(a, po)):
            break
    prompt = (
        f"The loop $L(s)=\\dfrac{{K}}{{s(s+{a})}}$ is closed with unity negative feedback. "
        f"The unit step response must overshoot its final value by at most {po} percent. The "
        "admissible gains form an interval $0<K\\leq K_{\\max}$. Find $K_{\\max}$ to 4 "
        "significant figures."
    )
    return prompt, (a, po)


def solve_symbolic(params):
    import sympy as sp

    a, po = params
    m = sp.log(sp.Rational(po, 100))
    zeta = -m / sp.sqrt(sp.pi**2 + m**2)
    return sp.Integer(a) ** 2 / (4 * zeta**2)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, po = params

    # Independent route: exact peak of the step response at t = pi/wd, solved for K.
    def overshoot(k):
        wn = np.sqrt(k)
        zeta = a / (2 * wn)
        wd = wn * np.sqrt(1 - zeta**2)
        t = np.pi / wd
        y = 1 - np.exp(-zeta * wn * t) * (np.cos(wd * t) + zeta * wn / wd * np.sin(wd * t))
        return 100 * (y - 1) - po

    k = brentq(overshoot, a * a / 4 * (1 + 1e-9), 1e7, xtol=1e-13, rtol=1e-15)
    assert numbers_match(overshoot(k), 0.0, rtol=0, atol=1e-9)
    return k
