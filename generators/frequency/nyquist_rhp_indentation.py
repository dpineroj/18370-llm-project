"""Nyquist count with an excluded boundary pole (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Nyquist count with an excluded boundary pole",
    family="nyquist-rhp-indentation", axis_a="A6", axis_b="B1",
    axis_c="C3", axis_d="D1",
)
CONVENTIONS = {"clockwise": "positive encirclement"}


def render(seed):
    rng = Random(seed)
    a = rng.randint(2, 6)
    b = a + rng.randint(1, 4)
    k = rng.choice([-1, 1]) * rng.randint(2, min(9, a*b*(b-a)-1))
    return (
        rf"A unity negative-feedback loop has $L(s)={k}/[s(s-{a})(s+{b})]$. "
        "Trace the imaginary axis upward, bypassing the origin on a vanishing "
        "semicircle in the open right half-plane, and close on a large right "
        "semicircle. Count clockwise image encirclements of $-1$ as positive. "
        "How many closed-loop poles lie strictly inside the right half-plane, "
        "counted with multiplicity? Give one integer.", (a, b, k)
    )


def solve_symbolic(params):
    from fractions import Fraction

    a, b, k = params
    assert b > a > 0 and k != 0
    # Routh first column for s(s-a)(s+b)+k.
    column = [1, b-a, -a*b-Fraction(k, b-a), k]
    assert all(column)
    return sum(x*y < 0 for x, y in zip(column, column[1:]))


def solve_numeric(params):
    import numpy as np
    from verify._lib.answer import numbers_match

    a, b, k = params
    radii = np.geomspace(1e-5, 1e4, 512)
    theta = np.linspace(-np.pi/2, np.pi/2, 257)
    contour = np.r_[-1j*radii[::-1], radii[0]*np.exp(1j*theta),
                    1j*radii, radii[-1]*np.exp(-1j*theta)]

    def pole_count(gain):
        image = 1 + gain/(contour*(contour-a)*(contour+b))
        steps = np.angle(image[1:]/image[:-1])
        assert max(abs(steps)) < np.pi/2
        return 1 - steps.sum()/(2*np.pi)

    result = pole_count(k)
    assert not numbers_match(result, pole_count(-k), rtol=0, atol=1e-8)
    return result
