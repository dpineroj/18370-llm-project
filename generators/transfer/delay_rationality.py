"""Finite-dimensional realizability of servo transport delay. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Finite-dimensional realizability of servo transport delay",
    "family": "delay-rationality",
    "axis_a": "A2",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"pure transport delay": "Every input waveform is shifted intact."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A positioning loop includes a pure transport delay of {n} seconds on "
        "its command link. True or false: a finite-dimensional continuous-time "
        "LTI state-space block can realize that link exactly for all inputs "
        "because a sufficiently long finite chain of first-order lags is itself "
        "an exact delay. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    # A nonzero delay has an exponential transfer, which is not rational.
    return n == 0


def solve_numeric(n):
    from functools import partial

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # Any finite lag chain begins responding before the transport front.
    from scipy.special import gammainc

    response = gammainc(4, 4 * (n / 2) / n)
    return close(response, 0)
