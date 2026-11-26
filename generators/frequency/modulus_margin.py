"""Modulus margin from peak sensitivity. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Modulus margin from peak sensitivity",
    "family": "modulus-margin",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"modulus margin": "Minimum distance of the loop locus from minus one."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A stable unity negative feedback loop has peak sensitivity magnitude "
        f"{n} over all frequencies. Define the modulus margin as the minimum "
        "distance of its Nyquist curve from minus one. Give the exact "
        "dimensionless modulus margin as a ratio.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.Rational(1, n)


def solve_numeric(n):
    from functools import partial

    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # Unit disturbance equals sensitivity times return difference at the worst frequency.
    d = brentq(lambda d: n * d - 1, 0, 1)
    assert close(d * n, 1)
    return d
