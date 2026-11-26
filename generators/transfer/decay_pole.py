"""Pole from a measured time constant. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Pole from a measured time constant",
    "family": "decay-pole",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "time constant": "Positive e-folding time of one decaying mode.",
    "unforced": "No input after release.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"A continuous-time first-order sensor has a single real mode. Its unforced "
        f"deviation from equilibrium, initially nonzero, has a time constant of {n} s "
        "(the deviation falls to its initial value divided by $e$). Give the exact pole "
        "in inverse seconds.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    return Fraction(-1, n)


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    pole = brentq(lambda p: np.exp(n * p) - np.exp(-1), -2, 0)
    assert numbers_match(np.exp(n * pole), np.exp(-1), atol=1e-11, rtol=0)
    return pole
