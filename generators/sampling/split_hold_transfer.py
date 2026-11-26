"""Discrete input map for a split computation interval. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Discrete input map for a split computation interval",
    "family": "split-hold-transfer",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"zero prehistory": "The stored prior command is zero before the first tick."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized position servo has $\\dot x=u$, sampling period one, zero "
        f"initial position and zero prehistory. During the first $1/{n}$ of each "
        "tick interval the actuator retains $v[k-1]$; during the remainder it "
        "applies the newly computed command $v[k]$. The logger outputs the "
        "position at the start of each interval, $y[k]=x(k)$. Give the exact "
        "one-sided transfer $Y(z)/V(z)$ as a single rational function in $z$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    z = sp.Symbol("z")
    return ((n - 1) * z + 1) / (n * z * (z - 1))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    z = sp.Symbol("z")
    x = 0.0
    prev = 0.0
    samples = []
    for k in range(4):
        samples.append(x)
        cmd = float(k == 0)
        x += (prev + (n - 1) * cmd) / n
        prev = cmd
    # An impulse leaves two nonzero increments. Recover both weights from the logged samples.
    a, b = np.diff(samples)[:2]
    assert close(n * a, round(n * a)) and close(n * b, round(n * b))
    return (round(n * a) * z + round(n * b)) / (n * z * (z - 1))
