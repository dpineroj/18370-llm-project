"""Linearized stiffness of a damped pendulum held at an angle.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Linearization",
    "family": "held-pendulum-linear-stiffness-w1a",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"normalized units": "dimensionless pendulum model"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A damped pendulum obeys $\ddot\theta+\dot\theta+\sin\theta=u$ in normalized units. "
        r"A constant input holds it at rest at $\theta=\pi/6$. Linearize about this "
        r"equilibrium and write the result as "
        r"$\delta\ddot\theta+\delta\dot\theta+k\,\delta\theta=\delta u$. Give $k$ exactly.",
        6,
    )


def solve_symbolic(div):
    import sympy as sp

    th = sp.Symbol("theta")
    return sp.diff(sp.sin(th), th).subs(th, sp.pi / div)


def solve_numeric(div):
    import numpy as np

    from verify._lib.answer import numbers_match

    x0, eps = np.pi / div, 1e-6
    k = (np.sin(x0 + eps) - np.sin(x0 - eps)) / (2 * eps)
    assert numbers_match(np.sin(x0), 0.5, atol=1e-12, rtol=0)
    return round(float(k), 9)
