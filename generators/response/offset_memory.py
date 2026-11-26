"""Tracking after actuator disconnection. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Tracking after actuator disconnection",
    "family": "offset-memory",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {
    "commanded torque is zero": "The speed integrator evolves freely after disconnection."
}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized flywheel speed servo follows $\\dot v=u$. A controller "
        f"applies $u={n}(1-v)$ from rest until $t=1$, after which its commanded "
        "torque is zero forever. True or false: the speed still converges to the "
        "original unit reference as $t$ tends to infinity. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.exp(-n) == 0


def solve_numeric(n):
    from functools import partial

    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    A = np.array([[-n, n], [0, 0]])
    at_switch = expm(A)[0, 1]
    return close(at_switch, 1)
