"""Integrated absolute error with transport lag. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Integrated absolute error with transport lag",
    "family": "delayed-error-area",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {
    "pure delay": "No output response before the lag expires.",
    "unit DC gain": "Final output equals the unit step.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A servo initially at rest has a pure delay of {n} seconds followed by a "
        f"stable first-order lag of time constant 2 s and unit DC gain. A unit step "
        f"is commanded at time zero. For dimensionless tracking error (command minus "
        f"output), give the exact integral of absolute error from zero to infinity in "
        f"seconds.",
        n,
    )


def solve_symbolic(n):
    # Error is one during transport, then exp(-h/2) for elapsed h.
    return n + 2


def solve_numeric(n):
    import numpy as np
    from scipy.integrate import quad

    from verify._lib.answer import numbers_match

    def error(t):
        return 1.0 if t < n else np.exp(-(t - n) / 2)

    a = quad(error, 0, n)[0]
    b = quad(error, n, np.inf)[0]
    assert numbers_match(error(n), 1, rtol=0, atol=1e-12)
    return a + b
