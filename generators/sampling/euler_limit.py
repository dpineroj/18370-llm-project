"""Euler stability of an oscillatory mode. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Euler stability of an oscillatory mode",
    family="euler-stable-step-interval",
    axis_a="A9",
    axis_b="B4",
    axis_c="C3",
    axis_d="D2",
)
CONVENTIONS = {
    "forward Euler": "explicit state update",
    "every initial state": "strict decay",
    "positive step": "unit-circle boundary excluded",
    "autonomous": "Zero input to the two displayed state equations.",
    "$\\dot x_1=": "First row specifies decay and coupling rates.",
    "$\\dot x_2=": "Second row specifies the other coupling and decay rates.",
    "$T$": "Step size in seconds.",
}


def render(seed):
    rng = Random(seed)
    a, w = rng.randint(1, 4), rng.randint(2, 6)
    assert a > 0 and w > 0
    return (
        f"A continuous-time autonomous system has $\\dot x_1=-{a}x_1-{w}x_2$, "
        f"$\\dot x_2={w}x_1-{a}x_2$. Use forward Euler: at each step add "
        "$T$ times the current derivative to the state. For which positive step "
        "sizes does every initial state converge to zero? Write the range as "
        "$0<T<U$, excluding both boundaries. Give only the exact $U$ in seconds.",
        (a, w),
    )


def solve_symbolic(params):
    from fractions import Fraction

    a, w = params
    # (1-aT)^2+(wT)^2<1 gives the open interval.
    return Fraction(2 * a, a * a + w * w)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, w = params
    matrix = np.array([[-a, -w], [w, -a]])

    def growth(step):
        return max(abs(np.linalg.eigvals(np.eye(2) + step * matrix))) - 1

    bound = brentq(growth, 1e-5, 5, xtol=1e-14)
    assert numbers_match(growth(bound), 0, rtol=0, atol=1e-12)
    return bound
