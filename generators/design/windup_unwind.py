"""Anti-windup back-calculation rate. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Anti-windup back-calculation rate",
    "family": "windup-unwind",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "tracking time constant": "Correction equals actuator mismatch divided by this time."
}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "In a PI anti-windup loop the ordinary error integral input is zero. The "
        f"actual actuator output is {n} V below the unsaturated controller "
        "command. The anti-windup correction to the integral contribution obeys "
        "the tracking time constant rule: actual minus commanded output divided "
        "by two seconds. Give the signed instantaneous rate of the integral "
        "contribution in V/s as an exact number.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.Rational(-n, 2)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # At zero error the integral state tracks the actual output as a first-order lag.
    A = np.array([[-0.5, 0], [0, 0]])
    initial = np.array([float(n), 1])
    h = 1e-5
    rate = ((expm(A * h) - expm(-A * h)) @ initial)[0] / (2 * h)
    assert close(2 * rate, round(2 * rate))
    return sp.Rational(round(2 * rate), 2)
