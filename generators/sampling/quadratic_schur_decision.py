"""Decide whether a discrete closed loop is stable from its quadratic characteristic polynomial.

Conventions: config/conventions.md.

z^2 + a1 z + a0 has both roots strictly inside the unit circle iff |a0| < 1 and |a1| < 1 + a0
(Jury). Seeds give both outcomes, with the failing condition varying between the two.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Discrete-time stability test",
    "family": "quadratic-schur-decision",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"strictly inside the unit circle": "strictly inside the unit circle"}


def _stable(a1, a0):
    return abs(a0) < 1 and abs(a1) < 1 + a0


def _signed(x):
    x = Fraction(x)
    return f"+{format(float(x), 'g')}" if x >= 0 else f"-{format(float(-x), 'g')}"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    want = seed % 2 == 0
    while True:
        a1 = Fraction(rng.choice(range(-19, 20)), 10)
        a0 = Fraction(rng.choice(range(-12, 13)), 10)
        margin = min(abs(1 - abs(a0)), abs(1 + a0 - abs(a1)))
        if a1 == 0 or a0 == 0 or margin < Fraction(1, 20) or _stable(a1, a0) != want:
            continue
        break
    prompt = (
        "A sampled-data closed loop has characteristic polynomial "
        f"$z^{{2}}{_signed(a1)}z{_signed(a0)}$. The discrete closed loop is stable when both "
        "roots lie strictly inside the unit circle. Is this closed loop stable? Answer true or "
        "false."
    )
    return prompt, (str(a1), str(a0))


def solve_symbolic(params):
    a1, a0 = (Fraction(x) for x in params)
    return _stable(a1, a0)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a1, a0 = (float(Fraction(x)) for x in params)
    roots = np.roots([1.0, a1, a0])
    radius = float(np.max(np.abs(roots)))
    assert not numbers_match(radius, 1.0, rtol=0, atol=1e-6)
    return bool(radius < 1)
