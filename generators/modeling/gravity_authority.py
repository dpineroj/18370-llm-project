"""Static feasibility under actuator limits. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Static feasibility under actuator limits",
    "family": "gravity-authority",
    "axis_a": "A1",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"inclusive": "Both torque limits are available."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized angle servo obeys $\\ddot q+2\\dot q+{n}\\sin q=u$ with "
        "torque limits $-2\\leq u\\leq2$, inclusive. At a constant commanded "
        "angle, zero tracking error requires a static equilibrium. Which "
        f"integers $m={n}\\sin q$ permit such an equilibrium? Give the complete "
        "integer set in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(-2, 3))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    possible = []
    for m in range(-n, n + 1):
        q = np.arcsin(m / n)
        u = np.clip(n * np.sin(q), -2, 2)
        if close(u - n * np.sin(q), 0):
            possible.append(m)
    return sp.FiniteSet(*possible)
