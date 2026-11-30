"""Unstable eigenvalue of a pendulum linearized about the upright.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Linearization",
    "family": "upright-pendulum-eigenvalue-w1a",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"upright": "equilibrium theta = pi"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An undamped pendulum obeys $\ddot\theta+4\sin\theta=0$ in normalized units, with "
        r"$\theta$ measured from the hanging position. Linearize about the upright "
        r"equilibrium $\theta=\pi$. Give the positive eigenvalue of the linearized model "
        r"exactly.",
        4,
    )


def solve_symbolic(g):
    import sympy as sp

    th = sp.Symbol("theta")
    slope = sp.diff(-g * sp.sin(th), th).subs(th, sp.pi)
    lam = sp.Symbol("lam")
    return max(sp.solve(lam**2 - slope, lam))


def solve_numeric(g):
    import numpy as np

    from verify._lib.answer import numbers_match

    eps = 1e-6
    slope = (-g * np.sin(np.pi + eps) + g * np.sin(np.pi - eps)) / (2 * eps)
    eig = np.linalg.eigvals(np.array([[0.0, 1.0], [slope, 0.0]])).real
    assert numbers_match(min(eig), -max(eig), atol=1e-6, rtol=0)
    return round(float(max(eig)), 8)
