"""Largest sampling period keeping a sampled integrator loop stable.

Conventions: config/conventions.md.

Plant K_p/s driven through a zero-order hold, sampled every T, with discrete proportional
feedback u[k] = K e[k]: closed-loop pole z = 1 - K K_p T, stable iff 0 < K K_p T < 2, so
T < 2/(K K_p).
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Sampling period and stability",
    "family": "integrator-sampling-period-limit",
    "axis_a": "A9",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"zero-order hold": "zero-order hold"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        kp = Fraction(rng.choice(["0.5", "2", "3", "4", "5"]))
        k = Fraction(rng.choice(["0.8", "1.5", "3", "6", "7"]))
        t = 2 / (k * kp)
        if t.denominator > 1:
            break
    f = lambda x: format(float(x), "g")  # noqa: E731
    prompt = (
        f"The plant $P(s)=\\dfrac{{{f(kp)}}}{{s}}$ (time in seconds) is driven through a "
        "zero-order hold and its output is sampled every $T$ seconds by a sampler synchronized "
        f"with the hold. A discrete proportional controller $u[k]={f(k)}\\,e[k]$ with "
        "$e[k]=r[k]-y[k]$ closes the loop. Find the supremum of the sampling periods $T>0$ for "
        "which the sampled closed loop is stable. Give it in seconds as an exact number."
    )
    return prompt, (str(kp), str(k))


def solve_symbolic(params):
    import sympy as sp

    kp, k = (sp.Rational(x) for x in params)
    t, z = sp.symbols("T z", positive=True)
    # ZOH equivalent of kp/s is kp T/(z - 1); closed loop z - 1 + k kp T = 0.
    pole = sp.solve(z - 1 + k * kp * t, z)[0]
    return sp.solve(sp.Eq(pole, -1), t)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq
    from scipy.signal import cont2discrete

    from verify._lib.answer import numbers_match

    kp, k = (float(Fraction(x)) for x in params)

    # Independent route: exact ZOH discretization of the state-space plant, then the
    # closed-loop spectral radius as a function of T.
    def radius(t):
        ad, bd, cd, _, _ = cont2discrete((np.zeros((1, 1)), np.array([[kp]]), np.eye(1),
                                          np.zeros((1, 1))), t, method="zoh")
        return float(abs(ad[0, 0] - bd[0, 0] * k * cd[0, 0])) - 1.0

    t = brentq(radius, 1e-3 / (k * kp), 1.5 * 2 / (k * kp) + 1, xtol=1e-15)
    assert numbers_match(radius(0.5 * t) < 0, True, rtol=0, atol=0)
    return t
