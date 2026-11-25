"""Velocity-feedback design. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Velocity-feedback design",
    family="critical-active-damping",
    axis_a="A8",
    axis_b="B5",
    axis_c="C2",
    axis_d="D3",
)
CONVENTIONS = {
    "opposes velocity": "negative velocity feedback",
    "repeated negative pole": "critical damping",
    "zero external force": "homogeneous dynamics",
    "displacement $x$ in metres": "Mass, drag and stiffness use SI units.",
    "force $u$ in newtons": "Actuator force acts on the right of the equation.",
    "nonnegative gain": "The admissible signed damping coefficient is k >= 0.",
}


def render(seed):
    rng = Random(seed)
    m, w = rng.randint(2, 5), rng.randint(2, 5)
    b = rng.randint(1, m)
    stiffness = m * w * w
    assert 0 < b < 2 * m * w
    return (
        "A mass on a spring with zero external force obeys $"
        f"{m}\\ddot x+{b}\\dot x+{stiffness}x=u$, with displacement $x$ in metres "
        "and force $u$ in newtons. An actuator opposes velocity with $u=-k\\dot x$. "
        "Choose the nonnegative gain yielding a repeated negative pole. "
        "Give the exact $k$ in N s/m.",
        (m, b, stiffness),
    )


def solve_symbolic(params):
    import sympy as sp

    m, b, k = params
    return 2 * sp.sqrt(m * k) - b


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    m, b, k = params

    def plant(gain):
        return np.array([[0, 1], [-k / m, -(b + gain) / m]])

    target = -np.sqrt(np.linalg.det(plant(0)))
    gain = brentq(lambda g: np.linalg.det(target * np.eye(2) - plant(g)), 0, 4 * (m + k))
    assert numbers_match(np.trace(plant(gain)), 2 * target, atol=1e-12, rtol=1e-12)
    return gain
