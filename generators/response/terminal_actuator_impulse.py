"""Impulse contribution at a servo switching instant. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Impulse contribution at a servo switching instant",
    "family": "terminal-actuator-impulse",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"impulse": "Integrate across the switch, including the entire jump."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized servo actuator reports $u=2(r-y)+{n}\\,d(r/2-y)/dt$. At a "
        "switch the reference jumps from $-2$ to $2$. The plant position is "
        "continuous, but the measured $y$ also includes a sensor reset and jumps "
        "from $1$ to $4$. All ordinary signals are bounded on each side. Give "
        "the signed area of the impulse in $u$ at that switch as one integer.",
        n,
    )


def solve_symbolic(n):
    return n * ((2 - (-2)) // 2 - (4 - 1))


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # Integrate a smooth approximation to both resets over the same shrinking transition.
    h = 1e-7
    t = np.linspace(-h, h, 1001)
    v = (t + h) / (2 * h)
    r = -2 + 4 * v
    y = 1 + 3 * v
    z = r / 2 - y
    area = np.trapezoid(n * np.gradient(z, t), t)
    assert close(area, round(area))
    return round(area)
