"""Identifying a plant from a closed-loop measurement. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Plant identification with calibrated sensor feedback",
    "family": "plant-from-closed-loop",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "zero initial conditions": "All ratios are zero-state continuous-time transfers.",
    "physical output": "Y is the plant output upstream of the sensor gain.",
}


def render(seed):
    n = Random(seed).randint(2, 8)
    assert n > 0  # Stable measured pole and nonzero numerator.
    return (
        "In normalized continuous time with zero initial conditions, a feedback test "
        "sets the plant input to $U(s)=R(s)-2Y(s)$, where $R$ is the reference and "
        "$Y$ is the physical output before the sensor gain. The exact measured "
        f"reference-to-output transfer is $Y(s)/R(s)={n}/(s+{2 * n})$. "
        "Give the plant transfer $Y(s)/U(s)$ as one reduced rational function of $s$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    measured = n / (s + 2 * n)
    return sp.cancel(measured / (1 - 2 * measured))


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    # Identify the first-order plant coefficients from two independent bench points:
    # sY + aY = bU for a monic plant denominator. The measured model has order one.
    points = np.array([1.0, 3.0])
    y = n / (points + 2 * n)
    u = 1 - 2 * y
    a, b = np.linalg.solve(np.column_stack((y, -u)), -points * y)
    assert all(numbers_match(v, round(v), atol=1e-9, rtol=0) for v in (a, b))
    return round(b) / (sp.Symbol("s") + round(a))
