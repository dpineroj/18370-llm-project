"""PID implementation and anti-windup. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "PID implementation and anti-windup",
    "family": "conditional-integration",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {
    "conditional integration": "Freeze only if error pushes the command farther into saturation."
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A position servo commands a valve with upper limit {n} V. Its unsaturated "
        f"command is {n + 1} V and instantaneous error is negative. Under conditional "
        f"integration the integrator freezes only when the proposed integral "
        f"increment drives the command farther beyond the active limit. Integral gain "
        f"is positive and the proposed increment has the sign of the error. Is the "
        f"integrator enabled at this instant? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    return (-1) * (n + 1 - n) < 0


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    def violation(u):
        return abs(u - np.clip(u, 0, n))

    return bool(
        violation(n + 1 - 0.25) < violation(n + 1)
        and numbers_match(violation(n + 1), 1, atol=1e-9, rtol=0)
    )
