"""Proportional gain giving a specified step error for a type-0 second-order plant.

Conventions: config/conventions.md.

P(s) = g/((s + a)(s + b)), unity negative feedback, C = K: e_ss = 1/(1 + K g/(a b)) for a unit
step, so K = (1/e - 1) a b / g. The closed loop is second order with positive coefficients,
stable for every K > 0.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Proportional control and steady-state error",
    "family": "proportional-gain-for-step-error",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "unity negative feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    g = rng.choice([2, 3, 4, 5, 10])
    a, b = sorted(rng.sample([1, 2, 3, 5, 6], 2))
    e = Fraction(rng.choice(["0.02", "0.04", "0.05", "0.1", "0.2"]))
    prompt = (
        f"The plant $P(s)=\\dfrac{{{g}}}{{(s+{a})(s+{b})}}$ is controlled by a proportional gain "
        "$K$ in unity negative feedback. Find the gain $K>0$ for which the steady-state error "
        f"$r-y$ to a unit step reference is exactly {format(float(e), 'g')}. Give $K$ exactly."
    )
    return prompt, (g, a, b, str(e))


def solve_symbolic(params):
    import sympy as sp

    g, a, b, e = params[0], params[1], params[2], sp.Rational(params[3])
    s, k = sp.Symbol("s"), sp.Symbol("K", positive=True)
    ess = sp.limit(s * (1 / s) / (1 + k * g / ((s + a) * (s + b))), s, 0)
    return sp.solve(sp.Eq(ess, e), k)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    g, a, b, e = params[0], params[1], params[2], float(Fraction(params[3]))

    def final_error(k):
        den = np.polyadd(np.poly([-a, -b]), [k * g])
        _, y = step(([k * g], den), T=np.linspace(0, 60, 6001))
        return 1 - y[-1]

    k = brentq(lambda x: final_error(x) - e, 1e-3, 1e5, xtol=1e-12)
    assert numbers_match(final_error(k), e, rtol=1e-9, atol=1e-12)
    return k
