"""DC gain of a two-lag system in decibels.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Bode magnitude at DC",
    "family": "dc-gain-decibels-w1b",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"dB": "20 log10 of the magnitude"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For $G(s)=\dfrac{100}{(s+1)(s+10)}$, give the low-frequency (DC) gain in dB, "
        r"exactly.",
        (100, 1, 10),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, b = params
    return sp.simplify(20 * sp.log(sp.Rational(k, a * b), 10))


def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    k, a, b = params
    _, h = signal.freqs([k], np.poly([-a, -b]), worN=[1e-9])
    db = 20 * np.log10(abs(h[0]))
    assert numbers_match(abs(h[0]), k / (a * b), atol=0, rtol=1e-12)
    return round(float(db), 9)
