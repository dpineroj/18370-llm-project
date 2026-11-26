"""Moving-average notch design. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Moving-average notch design",
    "family": "comb-window",
    "axis_a": "A9",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"equal weights": "Ordinary rectangular average."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A sampled servo uses a causal moving average of consecutive samples with "
        f"equal weights summing to one. Reject two additive sinusoidal sensor "
        f"disturbances, of periods {n} and {n + 1} samples, exactly for every phase. "
        f"Give the smallest positive integer window length in samples.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return int(sp.ilcm(n, n + 1))


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    for length in range(1, n * (n + 1) + 1):
        k = np.arange(length)
        if all(
            numbers_match(abs(np.exp(2j * np.pi * k / p).mean()), 0, atol=1e-10, rtol=0)
            for p in (n, n + 1)
        ):
            return length
    raise AssertionError("no common notch")
