"""Derivative kick on a reference change. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Derivative kick on a reference change",
    "family": "derivative-on-sensor",
    "axis_a": "A8",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "measurement only": "Derivative path sees no reference signal.",
    "ideal differentiator": "A jump would create an impulse.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A PID loop uses a proportional path on error and an ideal differentiator of "
        f"gain {n} on the negative measurement only. A reference step of amplitude 2 "
        f"occurs while the measured position is continuous and has bounded "
        f"derivative. Does the derivative path produce an impulse at the step "
        f"instant? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    # Delta coefficient equals derivative gain times the measurement jump.
    return -n * (0) != 0


def solve_numeric(n):
    from verify._lib.answer import numbers_match

    # Integrate the derivative contribution across a shrinking interval for a continuous ramp.
    h = 1e-8

    def area(width):
        return -n * 2 * width

    assert numbers_match(area(h) / area(2 * h), 0.5, atol=1e-12, rtol=0)
    intercept = 2 * area(h) - area(2 * h)
    return not numbers_match(intercept, 0, rtol=0, atol=1e-12)
