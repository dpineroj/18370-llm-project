"""Gain putting an integrator's 0 dB crossing at a given frequency.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Gain crossover design",
    "family": "integrator-crossover-gain-w1b",
    "axis_a": "A6",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"dB": "0 dB means magnitude equal to one"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An integrator controller $K/s$ with $K>0$ must have magnitude $0$ dB at $10$ "
        r"rad/s. Give the exact gain $K$.",
        10,
    )


def solve_symbolic(w):
    import sympy as sp

    k = sp.Symbol("k", positive=True)
    return sp.solve(sp.Eq(k / w, 1), k)[0]


def solve_numeric(w):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    k = brentq(lambda g: abs(g / (1j * w)) - 1, 1e-6, 1e6, xtol=1e-14)
    assert numbers_match(abs(k / (1j * w)), 1.0, atol=1e-12, rtol=0)
    return round(k, 10)
