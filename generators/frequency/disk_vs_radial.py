"""Distinguishing return difference and gain crossover. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Distinguishing return difference and gain crossover",
    "family": "disk-vs-radial",
    "axis_a": "A6",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"critical point": "Minus one in the complex loop plane."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A stable unity negative feedback servo has $L(s)={n}/(s+1)$. True or "
        "false: increasing frequency toward infinity moves the Nyquist point "
        "closer to the critical point than it is at the unity-magnitude "
        "crossover, even though the high-frequency loop magnitude is smaller. "
        "Answer true or false.",
        n,
    )


def solve_symbolic(n):
    # At crossover |1+L|^2=2+2/n; the limiting distance is one.
    return 1 < 2 + 2 / n


def solve_numeric(n):
    from functools import partial

    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    wc = brentq(lambda w: abs(n / (1 + 1j * w)) - 1, 0, 2 * n)
    dc = abs(1 + n / (1 + 1j * wc))
    far = abs(1 + n / (1 + 1j * 1e9))
    assert close(far, 1)
    return bool(far < dc)
