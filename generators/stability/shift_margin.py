"""Exponential decay margin of a closed loop. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Exponential decay margin of a closed loop",
    "family": "shift-margin",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"spectral abscissa": "Largest real part among eigenvalues."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "The poles of a continuous-time closed-loop system are a real pole at "
        f"minus {n + 2} and a conjugate pair with real part minus {n} and "
        "imaginary parts plus and minus two, all in inverse seconds. Define the "
        "decay margin as minus the spectral abscissa. Give the decay margin in "
        "inverse seconds as one integer.",
        n,
    )


def solve_symbolic(n):
    return min(n, n + 2)


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    A = np.array([[-n - 2, 0, 0], [0, -n, -2], [0, 2, -n]])
    rate = -max(np.linalg.eigvals(A).real)
    assert close(rate, round(rate))
    return round(rate)
