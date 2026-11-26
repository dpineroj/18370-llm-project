"""Scale invariance of normalized overshoot. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Scale invariance of normalized overshoot",
    "family": "linear-scaling",
    "axis_a": "A3",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"percent overshoot": "Peak excess divided by final step change."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A stable linear position servo starts from rest and has nonzero "
        "positive final gain. Its step response has a finite peak above its "
        "final value. True or false: multiplying a positive reference step by "
        f"{n} preserves percent overshoot because both peak excess and final "
        "change scale by the same factor. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.cancel(sp.Rational(n, n)) == 1


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    y = np.array([0.0, 1.3, 1.0])
    scaled = n * y
    return close((max(y) - y[-1]) / y[-1], (max(scaled) - scaled[-1]) / scaled[-1])
