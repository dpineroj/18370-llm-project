"""Reason for a step-response sign reversal. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Reason for a step-response sign reversal",
    "family": "inverse-step-reason",
    "axis_a": "A3",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D2",
    "choices": ["A", "B", "C"],
}
CONVENTIONS = {
    "initial rest": "All three states start at zero.",
    "unit step": "Input jumps to one at time zero.",
    "right derivatives": "Use post-step derivatives.",
}


def render(seed):
    n = Random(seed).randint(2, 5)
    assert n > 0
    return (
        f"From initial rest the normalized system $\\dot x_1=-{n}x_1+u$, "
        f"$\\dot x_2=-{n}x_2+x_1$, $\\dot x_3=-{n}x_3+x_2$ measures "
        f"$y=-x_2+{2 * n}x_3$. For a unit step, which argument correctly explains "
        "whether the output must take both signs? Use right derivatives at zero. "
        "A: the initial slope is negative and the final value positive. B: the slope "
        "is zero, the initial curvature negative and the final value positive. "
        "C: real negative poles force a nonnegative step response. Give only A, B, or C.",
        n,
    )


def solve_symbolic(n):
    # The first nonzero term is -t**2/2. Successive steady states are inverse powers of n.
    from fractions import Fraction

    steady = -Fraction(1, n * n) + 2 * n * Fraction(1, n**3)
    weights = (0, -1, 2 * n)
    initial_rates = (1, 0, 0)
    initial_accelerations = (-n, 1, 0)
    slope = sum(a * b for a, b in zip(weights, initial_rates, strict=True))
    curvature = sum(a * b for a, b in zip(weights, initial_accelerations, strict=True))
    assert steady > 0 and curvature < 0
    return "B" if slope == 0 else "A"


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    a = np.diag([-n] * 3) + np.diag([1, 1], -1)
    b = np.array([1, 0, 0])
    c = np.array([0, -1, 2 * n])

    def step(t):
        return c @ np.linalg.solve(a, (expm(a * t) - np.eye(3)) @ b)

    assert numbers_match(c @ b, 0, rtol=0, atol=0)
    return "B" if step(0.01) < 0 < step(30) else "C"
