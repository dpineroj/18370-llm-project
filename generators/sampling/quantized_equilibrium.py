"""Equilibria under quantized sampled feedback. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Equilibria under quantized sampled feedback",
    "family": "quantized-equilibrium",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"nearest integer": "The test state never produces a tie."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized cart obeys $\\dot x=u$. Every second a sampled controller "
        f"measures $x$ exactly and holds $u$ at the nearest integer to $-{n}x$ "
        f"until the next tick. Initially $x=1/{4 * n}$. True or false: this "
        "nonzero initial position persists at every sample and throughout every "
        "hold interval. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    return round(Fraction(-1, 4)) == 0


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    x = 1 / (4 * n)
    initial = x
    for _ in range(8):
        u = np.rint(-n * x)
        x += u
    return close(x, initial)
