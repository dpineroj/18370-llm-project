"""Exact preview compensation through a delayed actuator. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Exact preview compensation through a delayed actuator",
    "family": "disturbance-preview",
    "axis_a": "A8",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"preview": "Positive preview time advances the measured waveform."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "At initial rest the normalized disturbance and command channels to a "
        f"regulated output are $Y=e^{{-3s}}U/(s+1)+D/(s+1)$. A preview sensor gives "
        f"$M=e^{{{n}s}}D$, where preview time is measured in seconds. Retain the "
        "stabilizing feedback path $U=-Y/2+F(s)M$. Derive the unique compensator "
        "that makes $Y/D$ identically zero. Give $F(s)$ as one exact expression.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    return -sp.exp((3 - n) * s)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    s = sp.Symbol("s")
    points = np.array(
        [0.2, 0.4]
    )  # Solve the zero-output signal balance at positive real Laplace points.
    command = -np.exp(3 * points)
    measured = np.exp(n * points)
    ratios = command / measured
    slope = np.log(abs(ratios[1] / ratios[0])) / 0.2
    assert close(slope, round(slope))
    return int(np.sign(ratios[0])) * sp.exp(round(slope) * s)
