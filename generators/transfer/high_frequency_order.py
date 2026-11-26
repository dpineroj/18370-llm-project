"""Strict properness from relative degree. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Strict properness from relative degree",
    "family": "high-frequency-order",
    "axis_a": "A2",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "finite zeros": "The list counts multiplicities.",
    "minimal": "No common factors remain.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A minimal causal continuous-time rational SISO transfer has {n + 2} finite "
        f"poles and {n} finite zeros, counting multiplicities, and a nonzero "
        f"numerator. Can it have a nonzero instantaneous feedthrough from input to "
        f"output? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    return n == n + 2


def solve_numeric(n):
    import numpy as np
    from scipy.signal import tf2ss

    from verify._lib.answer import numbers_match

    num = np.poly(-np.arange(1, n + 1))
    den = np.poly(-np.arange(10, 12 + n))
    _, _, _, d = tf2ss(num, den)
    return not numbers_match(d.item(), 0, rtol=0, atol=1e-12)
