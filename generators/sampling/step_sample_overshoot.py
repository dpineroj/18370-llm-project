"""Step overshoot at the sampling instant. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Initial and limiting samples of a step response",
    "family": "step-sample-overshoot",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "one-sided z-transform": "The first term in each transform is the sample at k=0.",
    "initial rest": "All input and output samples before k=0 are zero.",
}


def render(seed):
    n = Random(seed).randint(3, 8)
    assert 0 < 1 / n < 1 / 2  # Stable pole, distinct from the zero.
    return (
        "A causal sampled servo at initial rest has one-sided z-transform "
        f"$Y(z)/U(z)=(2z-1)/(z-1/{n})$ for dimensionless input and output. "
        "A unit step is applied at sample $k=0$ and held thereafter. Does the first "
        "output sample $y[0]$ strictly exceed the limiting output as $k$ tends to infinity? "
        "Answer true or false.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    # Initial sample is the direct term. The stable transfer's DC gain gives the final level.
    return 2 > Fraction(n, n - 1)


def solve_numeric(n):
    from scipy.signal import lfilter

    from verify._lib.answer import numbers_match

    samples = lfilter([2, -1], [1, -1 / n], [1.0] * 64)
    assert numbers_match(samples[-1], samples[-2], rtol=0, atol=1e-12)
    return bool(samples[0] > samples[-1])
