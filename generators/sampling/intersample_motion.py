"""Intersample forced motion. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Intersample forced motion",
    "family": "intersample-motion",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"zero-order hold": "Keep each sampled command constant until the following tick."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"An ideal undamped stage satisfies $\\ddot x+{n * n}x=u$ in normalized time "
        f"and starts from rest at zero position. A zero-order hold applies $u=1$ "
        f"continuously, with sampling period $2\\pi/{n}$. The sampled positions all "
        f"equal zero. Is the continuous position identically zero throughout the "
        f"first hold interval? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # At the half period the step response is twice its static deflection.
    return sp.Rational(2, n * n) == 0


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    A = np.array([[0, 1, 0], [-n * n, 0, 1], [0, 0, 0]])
    sample = expm(A * (2 * np.pi / n))[0, 2]
    assert numbers_match(sample, 0, atol=1e-10, rtol=0)
    return numbers_match(expm(A * np.pi / n)[0, 2], 0, atol=1e-10, rtol=0)
