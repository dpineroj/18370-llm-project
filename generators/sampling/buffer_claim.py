"""Implementation of a fractional sample delay. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Implementation of a fractional sample delay",
    "family": "buffer-claim",
    "axis_a": "A9",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"whole samples": "The actuator can select only an unchanged past sample."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A sampled servo stores its commands in a shift register. At every tick "
        "it can output one delayed command, with the delay fixed at a "
        "nonnegative integer number of whole samples. True or false: this device "
        f"alone implements an exact delay of {2 * n + 1} half-sample periods for "
        "arbitrary continuous command waveforms. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    return (2 * n + 1) % 2 == 0


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    times = np.arange(2 * n + 2)
    return any(close(v, (2 * n + 1) / 2) for v in times)
