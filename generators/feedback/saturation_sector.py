"""Sector bound of an actuator saturation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Sector bound of an actuator saturation",
    "family": "saturation-sector",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "sector": "The output-to-input ratio for every nonzero input must lie in the stated interval."
}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A feedback actuator passes its normalized input unchanged between minus "
        f"{n} and plus {n} and clips to the nearest limit outside that "
        "interval. True or false: the actuator belongs to the closed sector from "
        "zero to one, where sector means the output-to-input ratio is in that "
        "interval for every nonzero real input. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    return n > 0


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    x = np.r_[-10 * n, -n, -0.5, 0.5, n, 10 * n]
    ratios = np.clip(x, -n, n) / x
    assert close(max(ratios), 1)
    return bool(np.all((ratios >= 0) & (ratios <= 1)))
