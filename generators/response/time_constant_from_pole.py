"""Time constant of a first-order system given its pole (and a distracting zero/gain).

Conventions: config/conventions.md.

G(s) = K(s + z)/(s + p): the single pole at -p gives time constant 1/p regardless of K and z.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Poles and time constants",
    "family": "time-constant-from-pole",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"time constant": "time constant"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    p = Fraction(rng.choice(["0.4", "0.8", "1.6", "2.5", "0.25", "3.2"]))
    k, z = rng.choice([2, 3, 5]), rng.choice([1, 4, 6])
    prompt = (
        f"The system $G(s)=\\dfrac{{{k}(s+{z})}}{{s+{format(float(p), 'g')}}}$ has time in "
        "seconds. "
        "What is the time constant of its exponential mode, in seconds? Give the exact value."
    )
    return prompt, (k, z, str(p))


def solve_symbolic(params):
    import sympy as sp

    s = sp.Symbol("s")
    pole = sp.solve(s + sp.Rational(params[2]), s)[0]
    return -1 / pole


def solve_numeric(params):
    import numpy as np
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    k, z, p = params[0], params[1], float(Fraction(params[2]))
    t = np.linspace(0, 20 / p, 20001)
    _, y = step(([k, k * z], [1.0, p]), T=t)
    # The mode e^{-t/tau}: y(t) - y(inf) decays by e^{-1} over one time constant.
    yinf = k * z / p
    dev = np.abs(y - yinf)
    i = int(np.argmin(np.abs(dev - dev[0] * np.exp(-1))))
    tau = t[i]
    assert numbers_match(tau, 1 / p, rtol=2e-3, atol=0)
    return 1 / p
