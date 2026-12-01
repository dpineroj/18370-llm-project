"""Classify a second-order step response as underdamped, critically damped, or overdamped.

Conventions: config/conventions.md.

G(s) = wn^2/(s^2 + c s + wn^2): zeta = c/(2 wn). zeta < 1 underdamped, = 1 critically damped,
> 1 overdamped. Seeds hit all three, with the critical case written so it is not obvious.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Damping classification",
    "family": "second-order-damping-class",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D1",
    "choices": ("underdamped", "critically damped", "overdamped"),
}
CONVENTIONS = {"critically damped": "critically damped"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    wn = rng.choice([2, 3, 4, 5, 6])
    c = {0: wn, 1: 2 * wn, 2: 3 * wn}[seed % 3]
    prompt = (
        f"Is the unit step response of $G(s)=\\dfrac{{{wn * wn}}}{{s^{{2}}+{c}s+{wn * wn}}}$ "
        "underdamped, critically damped, or overdamped? Answer with exactly one of: "
        "underdamped, critically damped, overdamped."
    )
    return prompt, (wn, c)


def solve_symbolic(params):
    import sympy as sp

    wn, c = params
    zeta = sp.Rational(c, 2 * wn)
    return "underdamped" if zeta < 1 else ("critically damped" if zeta == 1 else "overdamped")


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    wn, c = params
    roots = np.roots([1.0, c, wn * wn])
    if np.max(np.abs(roots.imag)) > 1e-6:
        return "underdamped"
    gap = abs(roots[0] - roots[1])
    if numbers_match(float(gap), 0.0, rtol=0, atol=1e-6):
        return "critically damped"
    return "overdamped"
