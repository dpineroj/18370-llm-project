"""Minimum of the step response of a nonminimum-phase system.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Inverse response",
    "family": "nonminimum-phase-undershoot-depth-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"unit step": "u(t)=1 for t>=0", "zero initial conditions": "zero-state response"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system $G(s)=\dfrac{1-s}{(s+1)^2}$ with zero initial conditions receives a unit "
        r"step. Its output first dips below zero before rising to $1$. Give the exact minimum "
        r"value of the output.",
        1,
    )


def solve_symbolic(z):
    import sympy as sp

    s = sp.Symbol("s")
    t = sp.Symbol("t", positive=True)
    y = sp.inverse_laplace_transform((z - s) / (s * (s + 1) ** 2), s, t)
    tmin = [r for r in sp.solve(sp.diff(y, t), t) if r > 0][0]
    return sp.simplify(y.subs(t, tmin))


def solve_numeric(z):
    import numpy as np
    from scipy.linalg import expm
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    # Controllable form of (z - s)/(s^2 + 2 s + 1); output y = z x1 - x2.
    a = np.array([[0.0, 1.0], [-1.0, -2.0]])

    def state(t):
        return np.linalg.solve(a, (expm(a * t) - np.eye(2)) @ np.array([0.0, 1.0]))

    def dy(t):
        x = state(t)
        dx = a @ x + np.array([0.0, 1.0])
        return z * dx[0] - dx[1]

    tmin = brentq(dy, 0.05, 3, xtol=1e-15)
    x = state(tmin)
    assert numbers_match(dy(tmin), 0.0, atol=1e-12, rtol=0)
    return float(z * x[0] - x[1])
