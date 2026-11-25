"""Velocity-feedback design for critical damping. Conventions: config/conventions.md.

Replaces design.velocity_damper (q2 d009, rejected): the premise now says the
actuator force is the only external force, and no unit coefficient is printed.
"""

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
    "no external force other than the actuator force": "u is the only input",
    "opposes velocity": "negative velocity feedback",
    "repeated negative pole": "critical damping of the closed loop",
}


def render(seed):
    rng = Random(seed)
    m, w = rng.randint(2, 5), rng.randint(2, 5)
    b = rng.randint(2, m + 1)
    stiffness = m * w * w
    assert 2 <= b < 2 * m * w
    return (
        "A mass-spring system with no external force other than the actuator force $u$ "
        f"obeys ${m}\\ddot x+{b}\\dot x+{stiffness}x=u$, with displacement $x$ in metres, "
        "force in newtons and time in seconds. The actuator opposes velocity: "
        "$u=-k\\dot x$. Find the nonnegative gain $k$ for which the closed loop has a "
        "repeated negative pole. Give the exact $k$ in N s/m.",
        (m, b, stiffness),
    )


def solve_symbolic(params):
    import sympy as sp

    m, b, stiffness = params
    # (b+k)^2 = 4 m stiffness, taking the root with k >= 0.
    return 2 * sp.sqrt(m * stiffness) - b


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    m, b, stiffness = params

    def closed(gain):
        return np.array([[0, 1], [-stiffness / m, -(b + gain) / m]])

    def discriminant(gain):
        return np.trace(closed(gain)) ** 2 - 4 * np.linalg.det(closed(gain))

    assert discriminant(0) < 0
    gain = brentq(discriminant, 0, 4 * (m + stiffness), xtol=1e-14)
    poles = np.linalg.eigvals(closed(gain))
    assert numbers_match(poles[0].real, poles[1].real, rtol=0, atol=1e-6) and poles.real.max() < 0
    return gain
