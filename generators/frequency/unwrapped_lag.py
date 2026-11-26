"""Continuous phase accumulation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Continuous phase accumulation",
    "family": "unwrapped-lag",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unwrapped": "Continue phase from zero frequency without principal-value resets."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A stable low-pass cascade has $G(s)=({n}/(s+{n}))^6$, with time in "
        f"seconds. Continue its unwrapped phase continuously from zero degrees at "
        f"zero frequency along positive angular frequencies. At {n} rad/s give the "
        f"signed phase in degrees as one integer.",
        n,
    )


def solve_symbolic(n):
    return -6 * 45


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    omega = np.linspace(0, n, 201)
    phase = np.unwrap(np.angle((n / (n + 1j * omega)) ** 6))
    angle = np.rad2deg(phase[-1])
    assert numbers_match(angle, round(angle), atol=1e-9, rtol=0)
    return round(angle)
