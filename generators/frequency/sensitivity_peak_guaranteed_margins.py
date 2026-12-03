"""Guaranteed gain and phase margins implied by a peak sensitivity M_s.

Conventions: config/conventions.md.

|1 + L| >= 1/M_s keeps L outside the circle of radius 1/M_s about -1. On the negative real axis
that gives GM >= M_s/(M_s - 1); on the unit circle it gives PM >= 2 asin(1/(2 M_s)).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Robustness margins from peak sensitivity",
    "family": "sensitivity-peak-guaranteed-margins",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"peak sensitivity": "peak sensitivity"}

PEAKS = {(2, 1): "2", (3, 2): "1.5", (4, 3): "\\frac{4}{3}", (5, 4): "1.25"}


def render(seed):
    assert isinstance(seed, int)
    key = sorted(PEAKS)[Random(seed).randrange(len(PEAKS))]
    prompt = (
        "A stable unity negative-feedback loop has peak sensitivity "
        f"$M_{{s}}=\\max_{{\\omega}}|1/(1+L(i\\omega))|={PEAKS[key]}$. Using only this value, "
        "give the guaranteed lower bounds on the gain margin (as a ratio, not in dB) and on "
        "the phase margin (in degrees) as an ordered pair (gain margin bound, phase margin "
        "bound). Give exact values."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    ms = sp.Rational(*key)
    x, phi = sp.symbols("x phi", positive=True)
    # Negative real axis: L = -x with |1 - x| = 1/M_s and x < 1, so GM = 1/x.
    xs = [v for v in sp.solve(sp.Eq(1 - x, 1 / ms), x) if 0 < v < 1]
    gm = sp.nsimplify(1 / xs[0])
    # Unit circle: L = -e^{i phi}, |1 - e^{i phi}| = 2 sin(phi/2) = 1/M_s.
    ph = sp.solve(sp.Eq(2 * sp.sin(phi / 2), 1 / ms), phi)
    pm = min(v for v in ph if v.is_positive)
    return (gm, sp.simplify(pm * 180 / sp.pi))


def solve_numeric(key):
    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    ms = key[0] / key[1]
    # Points where the circle |z + 1| = 1/M_s meets the negative real axis and the unit circle.
    x = brentq(lambda v: abs(-v + 1) - 1 / ms, 1e-9, 1 - 1e-12)
    phi = brentq(lambda p: abs(1 - np.exp(1j * p)) - 1 / ms, 1e-9, np.pi)
    gm, pm = 1 / x, np.degrees(phi)
    msr = sp.Rational(*key)
    gm_exact = msr / (msr - 1)
    pm_exact = 360 / sp.pi * sp.asin(1 / (2 * msr))
    assert numbers_match(gm, float(gm_exact), rtol=1e-10, atol=0)
    assert numbers_match(pm, float(pm_exact), rtol=1e-10, atol=0)
    return (gm_exact, pm_exact)
