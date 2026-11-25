"""First-order decay. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="First-order decay",
    family="residual-fraction-after-half-lives",
    axis_a="A3",
    axis_b="B1",
    axis_c="C1",
    axis_d="D4",
)
CONVENTIONS = {
    "remaining error": "relative to initial nonzero error",
    "halves": "exact decay per interval",
    "initially positive": "The denominator of the requested fraction is nonzero.",
    "seconds after the step": "Time is measured from the command step.",
}


def render(seed):
    rng = Random(seed)
    period, count = rng.randint(2, 6), rng.randint(3, 7)
    assert period > 0 and count > 0
    return (
        f"After a command step the remaining error of a first-order servo is initially "
        f"positive and halves exactly every {period} seconds. At {period * count} seconds "
        "after the step, what fraction of the initial error remains? Give the exact "
        "fraction.",
        (period, period * count),
    )


def solve_symbolic(params):
    from fractions import Fraction

    period, elapsed = params
    return Fraction(1, 2 ** (elapsed // period))


def solve_numeric(params):
    import numpy as np

    from verify._lib.numerics import integrate_twice

    period, elapsed = params
    _, y = integrate_twice(lambda t, x: -np.log(2) * x / period, (0, elapsed), [1.0], samples=9)
    return y[0, -1]
