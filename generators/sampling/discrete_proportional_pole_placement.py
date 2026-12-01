"""Proportional gain placing the closed-loop pole of a sampled first-order loop.

Conventions: config/conventions.md.

P(s) = 1/(s + a) through a zero-order hold with period T: P(z) = (1 - e^{-aT})/(a(z - e^{-aT})).
With u[k] = K e[k], the closed-loop pole is z = e^{-aT} - K(1 - e^{-aT})/a; setting it to z0
gives K = a(e^{-aT} - z0)/(1 - e^{-aT}), an exact expression in e.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Discrete pole placement",
    "family": "discrete-proportional-pole-placement",
    "axis_a": "A9",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"zero-order hold": "zero-order hold"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a = rng.choice([1, 2, 4, 5])
    t = Fraction(rng.choice(["0.1", "0.2", "0.25", "0.5"]))
    z0 = Fraction(rng.choice(["0.2", "0.3", "0.4", "0.5"]))
    prompt = (
        f"The plant $P(s)=\\dfrac{{1}}{{s+{a}}}$ (time in seconds) is driven through a zero-order "
        f"hold and sampled every $T={format(float(t), 'g')}$ s. A discrete proportional controller "
        "$u[k]=K\\,e[k]$ with $e[k]=r[k]-y[k]$ closes the loop. Find the gain $K$ that places the "
        f"closed-loop pole at $z={format(float(z0), 'g')}$. Give $K$ as an exact expression."
    )
    return prompt, (a, str(t), str(z0))


def solve_symbolic(params):
    import sympy as sp

    a, t, z0 = params[0], sp.Rational(params[1]), sp.Rational(params[2])
    k, z = sp.symbols("K z")
    p = sp.exp(-a * t)
    pz = (1 - p) / (a * (z - p))
    pole = sp.solve(sp.Eq(1 + k * pz, 0), z)[0]
    return sp.simplify(sp.solve(sp.Eq(pole, z0), k)[0])


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import cont2discrete

    from verify._lib.answer import numbers_match

    a, t, z0 = params[0], float(Fraction(params[1])), float(Fraction(params[2]))
    ad, bd, cd, _, _ = cont2discrete((np.array([[-a]], dtype=float), np.array([[1.0]]),
                                      np.array([[1.0]]), np.zeros((1, 1))), t, method="zoh")
    # Independent route: closed-loop pole ad - bd K cd = z0.
    k_num = (ad[0, 0] - z0) / (bd[0, 0] * cd[0, 0])
    sym = sp.Integer(a) * (sp.exp(-a * sp.Rational(params[1])) - sp.Rational(params[2])) / (
        1 - sp.exp(-a * sp.Rational(params[1])))
    assert numbers_match(float(sym), k_num, rtol=1e-12, atol=0)
    return sp.simplify(sym)
