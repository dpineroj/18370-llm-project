"""Equilibrium actuator bias. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Equilibrium actuator bias",
    "family": "pendulum-bias",
    "axis_a": "A1",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "positive torque": "Torque sign uses the stated equation.",
    "at rest": "Both angular derivatives vanish.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A pendulum with angle $\\theta$ measured from downward vertical obeys "
        f"$2\\ddot\\theta+3\\dot\\theta+{2 * n}\\sin\\theta=u$ in SI units, with positive "
        f"torque as written. Choose the constant actuator torque to hold it at rest "
        f"at $\\theta=\\pi/6$. Give the exact torque in N m.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return 2 * n * sp.sin(sp.pi / 6)


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def acceleration(u):
        return (u - 2 * n * np.sin(np.pi / 6)) / 2

    torque = brentq(acceleration, -2 * n, 2 * n)
    assert numbers_match(acceleration(torque), 0, rtol=0, atol=1e-12)
    return torque
