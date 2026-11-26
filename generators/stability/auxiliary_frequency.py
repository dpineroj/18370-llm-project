"""Oscillation frequency from a Routh auxiliary polynomial. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Oscillation frequency from a Routh auxiliary polynomial",
    "family": "auxiliary-frequency",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "zero row": "Use its preceding row as the auxiliary polynomial.",
    "rad/s": "Give the positive angular frequency.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"For a continuous-time closed-loop transfer with constant nonzero numerator "
        f"the denominator is $s^3+2s^2+{n * n}s+{2 * n * n}$, with time in seconds. Its "
        f"Routh array has a zero row. Use the preceding row to find the sustained "
        f"sinusoidal mode. Give the positive frequency in rad/s exactly.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.sqrt(sp.Integer(2 * n * n) / 2)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    p = np.roots([1, 2, n * n, 2 * n * n])
    modes = [r.imag for r in p if r.imag > 0 and numbers_match(r.real, 0, rtol=0, atol=1e-10)]
    assert len(modes) == 1
    return modes[0]
