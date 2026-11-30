"""Torsional natural frequency of two inertias on a shaft.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Mechanical modeling",
    "family": "free-free-torsional-frequency-w1a",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"normalized units": "consistent units, frequency in rad/s"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Two disks with inertias $J_1=1$ and $J_2=3$ are joined by a shaft of torsional "
        r"stiffness $k=12$ and spin freely with no other torques: "
        r"$J_1\ddot\theta_1=-k(\theta_1-\theta_2)$ and "
        r"$J_2\ddot\theta_2=k(\theta_1-\theta_2)$, in normalized units. Besides the "
        r"rigid-body motion there is one oscillatory mode. Give its natural frequency in "
        r"rad/s exactly.",
        (1, 3, 12),
    )


def solve_symbolic(params):
    import sympy as sp

    j1, j2, k = params
    return sp.sqrt(sp.Rational(k * (j1 + j2), j1 * j2))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    j1, j2, k = params
    stiff = np.array([[k, -k], [-k, k]], float)
    mass = np.diag([j1, j2]).astype(float)
    w2 = np.sort(np.linalg.eigvals(np.linalg.solve(mass, stiff)).real)
    assert numbers_match(w2[0], 0.0, atol=1e-9, rtol=0)
    return float(np.sqrt(w2[1]))
