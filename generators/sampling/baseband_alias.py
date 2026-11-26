"""Baseband alias. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Baseband alias",
    "family": "baseband-alias",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"uniform": "Evenly spaced ideal samples."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A cosine at {3 * n} Hz is sampled at a uniform rate of {4 * n} samples/s "
        f"starting at time zero, with zero phase. Give the frequency in Hz of the "
        f"identical sampled cosine in the closed baseband from zero to {2 * n} Hz as "
        f"one integer.",
        n,
    )


def solve_symbolic(n):
    return 4 * n - 3 * n


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    k = np.arange(8)
    y = np.cos(2 * np.pi * 3 * n * k / (4 * n))
    peak = np.argmax(abs(np.fft.rfft(y)))
    f = peak * 4 * n / len(k)
    assert numbers_match(f, round(f), atol=1e-9, rtol=0)
    return round(f)
