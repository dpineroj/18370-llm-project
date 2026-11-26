"""Attraction basin after a controller reset. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Attraction basin after a controller reset",
    "family": "reset-basin",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"post-reset": "Apply the initialization jump once before continuous feedback."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized position actuator has $\\dot x=u$ and feedback "
        f"$u=-(x+1)(x-2)(x-{n + 2})$. Before feedback starts a fixture sets "
        "the initialization $x(0^+)=2-x(0^-)$. Which integer pre-reset positions "
        f"from $-2$ through {n}, inclusive, lead to convergence to $-1$ under "
        "the post-reset dynamics? Give the integer set in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(1, n + 1))


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.integrate import solve_ivp

    allowed = []
    for m in range(-2, n + 1):
        trajectory = solve_ivp(
            lambda t, x: -(x + 1) * (x - 2) * (x - n - 2),
            (0, 3),
            [float(2 - m)],
            rtol=1e-9,
            atol=1e-11,
        )
        end = trajectory.y[0, -1]
        if close(end, -1):
            allowed.append(m)
    return sp.FiniteSet(*allowed)
