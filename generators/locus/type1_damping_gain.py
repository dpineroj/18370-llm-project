"""Gain giving a target damping ratio for a type-1 second-order loop.

Conventions: config/conventions.md.

L(s) = K/(s(s+a)) in unity negative feedback: closed loop s^2 + a s + K, so wn = sqrt(K) and
2 zeta wn = a, giving K = a^2/(4 zeta^2).
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Gain selection on a root locus",
    "family": "type1-second-order-damping-gain",
    "axis_a": "A5",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "unity negative feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a = rng.choice([2, 3, 4, 5, 6, 8, 10])
    zeta = Fraction(rng.choice(["0.4", "0.5", "0.6", "0.8", "0.25"]))
    prompt = (
        f"The loop $L(s)=\\dfrac{{K}}{{s(s+{a})}}$ is closed with unity negative feedback. Find "
        f"the gain $K>0$ for which the closed-loop poles have damping ratio "
        f"$\\zeta={format(float(zeta), 'g')}$. Give $K$ exactly."
    )
    return prompt, (a, str(zeta))


def solve_symbolic(params):
    import sympy as sp

    a, zeta = params[0], sp.Rational(params[1])
    k = sp.Symbol("K", positive=True)
    wn = sp.sqrt(k)
    return sp.solve(sp.Eq(2 * zeta * wn, a), k)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, zeta = params[0], float(Fraction(params[1]))

    # Independent route: damping ratio read from the closed-loop roots, solved for K.
    def damping(k):
        r = np.roots([1.0, a, k])[0]
        return -r.real / abs(r) - zeta

    k = brentq(damping, a * a / 4 + 1e-9, 1e6, xtol=1e-14)
    assert numbers_match(damping(k), 0.0, rtol=0, atol=1e-10)
    return k
