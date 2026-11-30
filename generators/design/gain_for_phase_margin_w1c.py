"""Proportional gain giving a 45 degree phase margin.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Gain adjustment for phase margin",
    "family": "gain-for-phase-margin-w1c",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "phase margin": "180 deg plus the loop phase at gain crossover",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $P(s)=\dfrac{1}{s(s+1)}$ is controlled by a proportional gain $K>0$ in "
        r"unity negative feedback. Choose $K$ so that the phase margin is exactly $45^\circ$. "
        r"Give $K$ exactly.",
        45,
    )


def solve_symbolic(pm):
    import sympy as sp

    w = sp.Symbol("w", positive=True)
    wc = sp.solve(sp.Eq(sp.atan(w), sp.pi / 2 - sp.rad(pm)), w)[0]
    return sp.simplify(wc * sp.sqrt(1 + wc**2))


def solve_numeric(pm):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    wc = brentq(lambda w: 90 - np.degrees(np.arctan(w)) - pm, 1e-6, 100, xtol=1e-15)
    k = abs(1j * wc * (1j * wc + 1))
    assert numbers_match(abs(k / (1j * wc * (1j * wc + 1))), 1.0, atol=1e-12, rtol=0)
    return k
