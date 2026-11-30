"""Frequency where a type-1 low-frequency asymptote crosses 0 dB.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Bode low-frequency asymptote",
    "family": "type1-asymptote-crossing-w1b",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"low-frequency asymptote": "the K_v/omega line of a type-1 loop"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"The type-1 loop $L(s)=\dfrac{20}{s(s+5)}$ has a low-frequency asymptote on "
        r"its Bode magnitude plot that is a straight line of slope $-20$ dB/decade. At "
        r"what frequency, in rad/s, does this low-frequency asymptote cross $0$ dB? "
        r"Give the exact value.",
        (20, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a = params
    s = sp.Symbol("s")
    return sp.limit(s * k / (s * (s + a)), s, 0)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    k, a = params
    # Low-frequency asymptote: the slope -20 line through |L(j w)| for w << a.
    w0 = 1e-6
    level = abs(k / (1j * w0 * (1j * w0 + a)))
    line = lambda w: level * w0 / w  # noqa: E731 - straight line of slope -20 dB/dec
    cross = brentq(lambda w: np.log10(line(w)), 1e-6, 1e6, xtol=1e-15)
    assert numbers_match(line(cross), 1.0, atol=1e-9, rtol=0)
    return round(cross, 7)
