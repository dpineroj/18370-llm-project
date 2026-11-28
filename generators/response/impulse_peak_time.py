"""Time of the peak of an overdamped impulse response.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Impulse response peak",
    "family": "impulse-response-peak-time",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"impulse response": "output for a unit impulse from zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system has $G(s)=\dfrac{1}{(s+1)(s+3)}$ with time in seconds and zero initial "
        r"conditions. Its impulse response rises from zero, peaks once and decays. Give the exact "
        r"time of the peak in seconds.",
        (1, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b = params
    t = sp.Symbol("t", positive=True)
    h = (sp.exp(-a * t) - sp.exp(-b * t)) / (b - a)
    return sp.solve(sp.diff(h, t), t)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b = params
    am = np.array([[0.0, 1.0], [-a * b, -(a + b)]])
    bm = np.array([0.0, 1.0])

    def slope(t):
        from scipy.linalg import expm

        return float((am @ expm(am * t) @ bm)[0])

    peak = brentq(slope, 0.01, 5, xtol=1e-15)
    assert numbers_match(slope(peak), 0.0, atol=1e-10, rtol=0)
    return peak
