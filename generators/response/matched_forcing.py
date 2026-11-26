"""Servo transient under pole-matched forcing. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Servo transient under pole-matched forcing",
    "family": "matched-forcing",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"zero initial error": "The homogeneous integration constant is fixed."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized closed-loop tracking error starts with zero initial error "
        f"and obeys $\\dot e+{n}e=e^{{-{n}t}}$ for $t\\geq0$, where the right side "
        "is an injected load waveform. Give the exact expression for $e(t)$ in "
        "normalized time.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t")
    return t * sp.exp(-n * t)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    t = sp.Symbol("t")
    h = 1 / n
    A = np.array([[-n, 1], [0, -n]])
    coef = expm(A * h)[0, 1] / (h * np.exp(-n * h))
    assert close(coef, 1)
    return round(coef) * t * sp.exp(-n * t)
