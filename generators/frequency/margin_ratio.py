"""Gain margin. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Gain margin",
    family="negative-real-crossing-margin",
    axis_a="A6",
    axis_b="B1",
    axis_c="C2",
    axis_d="D1",
)
CONVENTIONS = {
    "unity negative feedback": "loop sign",
    "rad/s": "positive angular frequency",
    "gain margin as a ratio": "reciprocal loop magnitude at negative-real crossing",
    "$L(s)=": "The displayed scalar gain and three poles specify the loop.",
    "negative real": "Use the positive phase crossover only.",
}


def render(seed):
    rng = Random(seed)
    a, g = rng.randint(1, 4), rng.randint(2, 7)
    assert a > 0 and 0 < g < 20 * a**3
    return (
        f"A continuous-time unity negative feedback loop has "
        f"$L(s)={g}/[s(s+{a})(s+{4 * a})]$. At positive angular frequency "
        "$\\omega$ in rad/s, find the gain margin as a ratio, defined as "
        "$1/|L(j\\omega)|$ where the loop response is negative real. "
        "Give the exact dimensionless ratio.",
        (a, g),
    )


def solve_symbolic(params):
    from fractions import Fraction

    a, g = params
    # Imaginary denominator w(4a^2-w^2) has one positive zero at 2a.
    return Fraction(20 * a**3, g)


def solve_numeric(params):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, g = params

    def loop(w):
        s = 1j * w
        return g / (s * (s + a) * (s + 4 * a))

    w = brentq(lambda w: loop(w).imag, a / 3, 7 * a, xtol=1e-14)
    assert loop(w).real < 0 and numbers_match(loop(w).imag, 0, rtol=0, atol=1e-12)
    return 1 / abs(loop(w))
