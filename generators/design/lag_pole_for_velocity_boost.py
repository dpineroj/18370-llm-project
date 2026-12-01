"""Lag compensator pole that multiplies the velocity constant by a given factor.

Conventions: config/conventions.md.

A type-1 loop G(s) with velocity constant K_v gets the lag C(s) = (s + z)/(s + p), whose DC gain
is z/p. The new velocity constant is K_v z / p, so p = z / N for a boost by factor N. Verbal
specification with the zero location stated.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Lag compensator design",
    "family": "lag-pole-velocity-boost",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"velocity error constant": "velocity error constant"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        z = Fraction(rng.choice(["0.05", "0.1", "0.15", "0.2", "0.3", "0.4", "0.5"]))
        n = rng.choice([3, 4, 6, 7, 8, 12, 15])
        kv = rng.choice([2, 3, 4, 5, 10])
        if (z / n).denominator > 1:
            break
    prompt = (
        f"A unity-feedback servo has a type-1 loop with velocity error constant $K_{{v}}={kv}$ "
        "per second. A lag compensator $C(s)=\\dfrac{s+z_{c}}{s+p_{c}}$ with its zero at "
        f"$z_{{c}}={format(float(z), 'g')}$ rad/s is inserted in series, and nothing else "
        f"changes. Choose the pole $p_{{c}}>0$ so that the new velocity error constant is "
        f"exactly {n} times the old one. Give $p_{{c}}$ in rad/s as an exact number."
    )
    return prompt, (str(z), n, kv)


def solve_symbolic(params):
    import sympy as sp

    z, n, kv = sp.Rational(params[0]), params[1], params[2]
    p = sp.Symbol("p", positive=True)
    s = sp.Symbol("s")
    comp = (s + z) / (s + p)
    new_kv = kv * sp.limit(comp, s, 0)
    return sp.solve(sp.Eq(new_kv, n * kv), p)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    z, n, kv = float(Fraction(params[0])), params[1], params[2]
    # Independent route: build a concrete type-1 plant G = 2 K_v/(s(s+2)), so s G(s) = 2 K_v/(s+2)
    # has no removable singularity; evaluate s L(s) at s = 0 and solve for the pole.
    def ratio(p):
        s = 0.0
        s_times_plant = kv * 2.0 / (s + 2.0)
        return (s_times_plant * (s + z) / (s + p)) / kv - n

    p = brentq(ratio, 1e-6, z, xtol=1e-16)
    assert numbers_match(ratio(p), 0.0, rtol=0, atol=1e-6)
    assert np.isfinite(p)
    return float(p)
