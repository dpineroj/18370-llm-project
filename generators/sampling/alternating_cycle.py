"""Periodic discrete state transitions. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q3",
    topic="Periodic discrete state transitions",
    family="limiting-cycle-least-period",
    axis_a="A9",
    axis_b="B1",
    axis_c="C3",
    axis_d="D2",
)
CONVENTIONS = {
    "even ticks": "first update is the upper shear",
    "odd ticks": "second update is the lower shear",
    "least positive integer": "period of the limiting state sequence",
    "Euclidean norm": "full-state convergence",
    "zero-input": "No forcing terms.",
    "$(x_0,y_0)=(1,0)$": "The initial vector is fixed.",
    "pre-update": "Both right-hand coordinates are taken at tick k.",
    "$v_k=(x_k,y_k)$": "The performance condition concerns the full vector.",
}


def render(seed):
    from fractions import Fraction

    # Tune the shear explicitly to put a two-tick eigenvalue at -1.
    n = 2 if seed == 0 else Random(seed).randint(2, 5)
    r = Fraction(1, n)
    shear = 1 + r * r
    assert 0 < r < 1 and shear**2 - 2 * r * r == 1 + r**4
    return (
        f"A zero-input system starts at $(x_0,y_0)=(1,0)$. At even ticks $k$ update "
        f"$(x,y)$ to $(x/{n}+({shear})y,y/{n})$; at odd ticks update to "
        f"$(x/{n},-({shear})x+y/{n})$. Both coordinates on the right are pre-update "
        "values. Let $v_k=(x_k,y_k)$. Find the least positive integer $m$ for which "
        "$\\|v_{k+m}-v_k\\|$ tends to zero as $k$ tends to infinity, using the "
        "Euclidean norm. Give the integer, or give zero if no such integer exists.",
        (r, shear),
    )


def solve_symbolic(params):
    import sympy as sp

    r, h = map(sp.Rational, params)
    upper = sp.Matrix([[r, h], [0, r]])
    lower = sp.Matrix([[r, 0], [-h, r]])
    cycle = lower * upper
    assert cycle.eigenvals() == {-1: 1, -(r**4): 1}
    # Spectral projection of the starting state onto the non-decaying mode.
    v = (cycle + r**4 * sp.eye(2)) * sp.Matrix([1, 0]) / (-1 + r**4)
    orbit = [v, upper * v, -v, -upper * v]
    return next(m for m in range(1, 5) if all(orbit[i] == orbit[(i + m) % 4] for i in range(4)))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    r, h = map(float, params)
    x, y = 1.0, 0.0
    history = []
    for k in range(96):
        history.append(np.array([x, y]))
        x, y = (r * x + h * y, r * y) if k % 2 == 0 else (r * x, -h * x + r * y)
    assert np.linalg.norm(history[80]) > 0.1
    for m in range(1, 9):
        error = max(np.linalg.norm(history[i] - history[i + m]) for i in range(72, 80))
        if numbers_match(error, 0, atol=1e-11, rtol=0):
            return m
    return 0
