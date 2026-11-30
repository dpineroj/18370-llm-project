"""Time for an underdamped step response to first reach its final value.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Rise time",
    "family": "zero-to-final-rise-time-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unit step": "u(t)=1 for t>=0",
    "first reaches": "smallest t > 0 with y(t) = y_final",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A servo has closed-loop transfer function $T(s)=\dfrac{5}{s^2+2s+5}$ with time in "
        r"seconds and zero initial conditions. For a unit step, give the exact time at which "
        r"the output first reaches its final value.",
        (2, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    b, c = params
    sigma = sp.Rational(b, 2)
    wd = sp.sqrt(c - sigma**2)
    return (sp.pi - sp.atan(wd / sigma)) / wd


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import expm
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    b, c = params
    a = np.array([[0.0, 1.0], [-c, -b]])

    def y(t):
        x = np.linalg.solve(a, (expm(a * t) - np.eye(2)) @ np.array([0.0, 1.0]))
        return c * x[0]

    t1 = brentq(lambda t: y(t) - 1.0, 0.1, 2.0, xtol=1e-15)
    grid = np.linspace(0.01, t1 - 1e-6, 2000)
    assert all(y(t) < 1 for t in grid) and numbers_match(y(t1), 1.0, atol=1e-12, rtol=0)
    return t1
