"""Gear ratio that maximizes load acceleration for a given motor torque (inertia matching).

Conventions: config/conventions.md.

Motor inertia J_m drives load inertia J_L through an ideal gear with ratio n (motor turns per load
turn). Load acceleration n T/(n^2 J_m + J_L) is maximized at n = sqrt(J_L/J_m).
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Actuator sizing and gearing",
    "family": "inertia-matching-gear-ratio",
    "axis_a": "A1",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"ideal, lossless gear": "ideal, lossless gear"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        jm = Fraction(rng.choice(["0.002", "0.004", "0.005", "0.01", "0.02"]))
        jl = Fraction(rng.choice(["0.08", "0.1", "0.5", "0.8", "1.2", "2"]))
        ratio = jl / jm
        if int(ratio**0.5) ** 2 != ratio:
            break
    prompt = (
        f"A motor with rotor inertia ${format(float(jm), 'g')}\\,\\mathrm{{kg\\,m^{{2}}}}$ drives "
        f"a pure inertia load of ${format(float(jl), 'g')}\\,\\mathrm{{kg\\,m^{{2}}}}$ through an "
        "ideal, lossless gear with ratio "
        "$n$ (the motor turns $n$ times per load turn). Friction and gear inertia are negligible. "
        "For a fixed motor torque, which ratio $n>0$ gives the largest load angular "
        "acceleration? Give $n$ exactly."
    )
    return prompt, (str(jm), str(jl))


def solve_symbolic(params):
    import sympy as sp

    jm, jl = (sp.Rational(x) for x in params)
    n, t = sp.symbols("n T", positive=True)
    accel = n * t / (n**2 * jm + jl)
    crit = [c for c in sp.solve(sp.diff(accel, n), n) if c.is_positive]
    assert len(crit) == 1
    return sp.nsimplify(crit[0])


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import minimize_scalar

    from verify._lib.answer import numbers_match

    jm, jl = (float(Fraction(x)) for x in params)
    res = minimize_scalar(lambda n: -n / (n * n * jm + jl), bounds=(1e-3, 1e4), method="bounded",
                          options={"xatol": 1e-12})
    exact = np.sqrt(jl / jm)
    assert numbers_match(res.x, exact, rtol=1e-6, atol=0)
    return float(exact)
