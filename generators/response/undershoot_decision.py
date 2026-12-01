"""Decide whether a stable step response starts in the wrong direction (initial undershoot).

Conventions: config/conventions.md.

For a stable G with real zeros, the step response initially moves opposite to its final value iff
G has an odd number of real right-half-plane zeros. Seeds mix LHP and RHP zeros, sign-flipped
numerators (negative DC gain) and relative degree one or two.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Nonminimum-phase step response",
    "family": "initial-undershoot-decision",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"final value": "final value"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    z = rng.choice([1, 2, 3, 4])
    rhp = seed % 2 == 0
    flip = rng.randrange(2) == 1
    poles = sorted(rng.sample([1, 2, 3, 5], rng.choice([2, 3])))
    # numerator c (s - zero) with zero = +z (RHP) or -z (LHP); c = +-1.
    if rhp:
        num = f"s-{z}" if flip else f"{z}-s"
    else:
        num = f"-(s+{z})" if flip else f"s+{z}"
    den = "".join(f"(s+{p})" for p in poles)
    prompt = (
        f"Does the unit step response of the stable system $G(s)=\\dfrac{{{num}}}{{{den}}}$ "
        "initially move in the direction opposite to its final value? Answer true or false."
    )
    zero = z if rhp else -z
    sign = (1 if flip else -1) if rhp else (-1 if flip else 1)
    return prompt, (sign, zero, tuple(poles))


def solve_symbolic(params):
    import sympy as sp

    sign, zero, poles = params
    s, t = sp.symbols("s t", positive=True)
    g = sign * (s - zero) / sp.prod([s + p for p in poles])
    final = g.subs(s, 0)
    # The first nonzero derivative of y at 0+ is lim s^{r} * s G(s) / s = lim s^{r} G(s).
    r = len(poles) - 1
    first = sp.limit(s**r * g, s, sp.oo)
    assert final != 0 and first != 0
    return bool(sp.sign(first) != sp.sign(final))


def solve_numeric(params):
    import numpy as np
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    sign, zero, poles = params
    t = np.linspace(0, 1e-3, 2001)
    _, y = step(([sign, -sign * zero], np.poly([-p for p in poles])), T=t)
    final = sign * (-zero) / np.prod(poles)
    early = y[-1]
    assert numbers_match(float(abs(early) > 0), 1.0, rtol=0, atol=0)
    return bool(np.sign(early) != np.sign(final))
