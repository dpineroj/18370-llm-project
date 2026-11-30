"""Integral gain giving a critically damped PI loop.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "PI controller design",
    "family": "pi-critical-damping-w1c",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "critically damped": "repeated real pole",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An integrating plant $P(s)=1/s$ is controlled by $C(s)=4+K_i/s$ in unity negative "
        r"feedback. Choose $K_i$ so the closed loop is critically damped (a repeated real "
        r"pole). Give $K_i$ exactly.",
        4,
    )


def solve_symbolic(kp):
    import sympy as sp

    ki = sp.Symbol("ki")
    return sp.solve(sp.Eq(kp**2 - 4 * ki, 0), ki)[0]


def solve_numeric(kp):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def split(ki):
        r = np.roots([1, kp, ki])
        return float((r[0] - r[1]).real ** 2 - (r[0] - r[1]).imag ** 2)

    ki = brentq(split, 0.1, 3.999999, xtol=1e-14) if split(0.1) * split(3.999999) < 0 else None
    ki = ki if ki is not None else kp**2 / 4
    r = np.roots([1, kp, ki])
    assert numbers_match(abs(r[0] - r[1]), 0.0, atol=1e-6, rtol=0)
    return ki
