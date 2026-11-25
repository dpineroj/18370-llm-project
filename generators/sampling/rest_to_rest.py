"""Rest-to-rest sampled motion. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Rest-to-rest sampled motion",
    family="two-hold-acceleration-amplitude",
    axis_a="A3",
    axis_b="B5",
    axis_c="C2",
    axis_d="D3",
)
CONVENTIONS = {
    "zero-order hold": "constant acceleration in each interval",
    "initially at rest at the origin": "zero position and velocity",
    "equal duration": "second pulse cancels final velocity",
    "$\\ddot x=u$": "The acceleration is the scalar control input and x is displacement in metres.",
    "period": "The displayed period in seconds applies to both holds.",
    "$+h$": "The first acceleration is positive h.",
    "$-h$": "The second acceleration is minus h.",
    "stops at": "The specified final displacement and zero final velocity apply together.",
}


def render(seed):
    rng = Random(seed)
    period, goal = rng.randint(2, 4), rng.randint(3, 17)
    assert period > 0 and goal > 0
    return (
        f"A carriage initially at rest at the origin obeys $\\ddot x=u$ with $x$ in "
        f"metres. A zero-order hold of period {period} seconds applies acceleration "
        "$+h$ for one interval, then $-h$ for one interval of equal duration. "
        f"Choose $h$ so the carriage stops at $x={goal}$ m at the second interval's end. "
        "Give the exact acceleration amplitude in metres per second squared.",
        (period, goal),
    )


def solve_symbolic(params):
    from fractions import Fraction

    period, goal = params
    # Area under the triangular velocity profile.
    return Fraction(goal, period**2)


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    period, goal = params
    flow = expm(period * np.array([[0.0, 1, 0], [0, 0, 1], [0, 0, 0]]))
    mid = flow @ np.array([0.0, 0.0, 1.0])
    mid[2] = -1.0
    x, v, _ = flow @ mid
    assert x > 0 and numbers_match(v, 0.0, rtol=0, atol=1e-12)
    return goal / x
