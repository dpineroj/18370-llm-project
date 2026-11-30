"""Resonant peak magnitude from the damping ratio.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Resonant peak",
    "family": "resonant-peak-magnitude-w1b",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
    "sig_figs": 4,
}
CONVENTIONS = {
    "resonant peak": "maximum of |T(j omega)| over omega",
    "4 significant figures": "rounded answer",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A standard second-order closed loop "
        r"$T(s)=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$ has damping ratio "
        r"$\zeta=0.3$. Give its resonant peak, the maximum of $|T(j\omega)|$ over "
        r"$\omega$, as a plain ratio to 4 significant figures.",
        (3, 10),
    )


def solve_symbolic(params):
    import sympy as sp

    num, den = params
    z = sp.Rational(num, den)
    return 1 / (2 * z * sp.sqrt(1 - z**2))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    num, den = params
    zeta = num / den
    # Peak where d|den|^2/du = 0 with u = w^2 (wn = 1): u = 1 - 2 zeta^2.
    u = brentq(lambda x: -2 * (1 - x) + 4 * zeta**2, 0, 1, xtol=1e-15)
    peak = 1 / abs((1j * np.sqrt(u)) ** 2 + 2 * zeta * 1j * np.sqrt(u) + 1)
    assert numbers_match(peak, 1 / (2 * zeta * np.sqrt(1 - zeta**2)), atol=1e-12, rtol=0)
    return float(peak)
