"""Nyquist count with unstable open-loop poles. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Nyquist count with unstable open-loop poles",
    "family": "stability-from-winding",
    "axis_a": "A6",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"clockwise": "Positive encirclements here mean clockwise."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A continuous-time servo has {n} right-half-plane open-loop poles, "
        "counting multiplicities, and none on the imaginary axis. The full "
        "Nyquist curve for unity negative feedback avoids minus one and winds "
        f"around it {n} times counterclockwise. Using the convention that the "
        "signed clockwise count equals closed-loop minus open-loop "
        "right-half-plane pole count, True or false: the closed loop has no "
        "right-half-plane poles. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    return n - n == 0


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # Recover signed winding numerically from a representative counterclockwise contour.
    theta = np.linspace(0, 2 * n * np.pi, 501)
    curve = -1 + np.exp(1j * theta)
    ccw = np.unwrap(np.angle(1 + curve))[-1] / (2 * np.pi)
    assert close(ccw, round(ccw))
    return n - round(ccw) == 0
