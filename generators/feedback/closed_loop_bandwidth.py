"""Closed-loop -3 dB bandwidth of a second-order servo.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Closed-loop bandwidth",
    "family": "closed-loop-bandwidth",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"bandwidth": "lowest frequency where |T(jw)| = |T(0)|/sqrt(2)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A servo has closed-loop transfer function $T(s)=\dfrac{16}{s^2+4\sqrt{2}\,s+16}$, "
        r"time in seconds. Define the bandwidth as the lowest frequency $\omega_B>0$ at which "
        r"$|T(j\omega_B)|=|T(0)|/\sqrt{2}$. Give the exact bandwidth in rad/s.",
        16,
    )


def solve_symbolic(wn2):
    import sympy as sp

    w = sp.Symbol("w", positive=True)
    s = sp.I * w
    mag2 = sp.simplify(sp.Abs(wn2 / (s**2 + 4 * sp.sqrt(2) * s + wn2)) ** 2)
    roots = sp.solve(sp.Eq(mag2, sp.Rational(1, 2)), w)
    return min(roots)


def solve_numeric(wn2):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def gap(w):
        s = 1j * w
        return abs(wn2 / (s**2 + 4 * np.sqrt(2) * s + wn2)) - 1 / np.sqrt(2)

    assert gap(0.01) > 0 and numbers_match(gap(1e4), -1 / np.sqrt(2), atol=1e-6, rtol=0)
    return brentq(gap, 0.01, 100, xtol=1e-15)
