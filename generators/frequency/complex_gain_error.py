"""Multiplicative error at a Nyquist stability boundary. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Multiplicative error at a Nyquist stability boundary",
    "family": "complex-gain-error",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"reciprocal loop": "The analyzer reports inverse nominal loop transfer."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "At a test frequency a feedback analyzer reports the reciprocal loop "
        f"value as two minus {n} times the imaginary unit. Its phasors use the "
        "opposite time convention to the controller, so the controller's "
        "reciprocal loop value is the complex conjugate of the report. Unity "
        "negative feedback reaches its critical point when the actual loop "
        "equals minus one. A complex gain error multiplies the nominal loop by "
        "one plus that error. Give the signed imaginary part of the critical "
        "gain error in the controller convention as one integer.",
        n,
    )


def solve_symbolic(n):
    return -n


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.optimize import root

    L = 1 / np.conj(2 - 1j * n)

    def residual(v):
        z = 1 + (1 + v[0] + 1j * v[1]) * L
        return [z.real, z.imag]

    sol = root(residual, [0.0, 0.0])
    assert sol.success and close(sol.x[1], round(sol.x[1]))
    return round(sol.x[1])
