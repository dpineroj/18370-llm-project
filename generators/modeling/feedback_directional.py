"""Directional derivative along a linked perturbation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Directional derivative along a linked perturbation",
    "family": "feedback-directional",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"signed perturbation": "Both channels move together along the stated direction."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized feedback test displaces the plant state and setpoint "
        "together: the local measurement is $y=x^2+xr$, and the test injects a "
        f"signed perturbation $h$ along $(x,r)=({n}+h,-{n}-2h)$. Give the exact "
        "coefficient of the term linear in $h$ in the actuator law $u=-g y$ as "
        "an expression in $g$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    g = sp.Symbol("g")
    h = sp.Symbol("h")
    x = n + h
    r = -n - 2 * h
    return sp.expand(-g * (x * x + x * r)).coeff(h, 1)


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    g = sp.Symbol("g")
    h = 0.125

    def u(d):
        x = n + d
        r = -n - 2 * d
        return -(x * x + x * r)

    slope = (u(h) - u(-h)) / (2 * h)
    assert close(slope, round(slope))
    return round(slope) * g
