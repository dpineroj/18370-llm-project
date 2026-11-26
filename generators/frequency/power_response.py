"""Squared sinusoidal gain. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Squared sinusoidal gain",
    "family": "power-response",
    "axis_a": "A6",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "sinusoidal steady state": "Stable continuous-time transfer evaluated on the imaginary axis.",
    "angular frequency": "Frequency is in rad/s.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0 and n != n + 2
    return (
        f"A stable real filter has $G(s)=(s+{n})/(s+{n + 2})$ with time in seconds. "
        "In sinusoidal steady state at angular frequency $w$ in rad/s, find the square of "
        "the output-to-input amplitude ratio. Give an exact rational function of $w$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    w = sp.Symbol("w", real=True)
    return (w * w + n * n) / (w * w + (n + 2) ** 2)


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    # Monic first-order numerator/denominator give (w**2+b)/(w**2+d). Identify b,d from data.
    freq = np.array([0.0, n + 2.0])
    vals = abs((1j * freq + n) / (1j * freq + n + 2)) ** 2
    b, d = np.linalg.solve(np.column_stack((np.ones(2), -vals)), (vals - 1) * freq**2)
    assert all(numbers_match(x, round(x), rtol=0, atol=1e-9) for x in (b, d))
    w = sp.Symbol("w", real=True)
    return (w * w + round(b)) / (w * w + round(d))
