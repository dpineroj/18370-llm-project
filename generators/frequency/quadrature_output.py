"""Sinusoidal output from quadrature data. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Sinusoidal output from quadrature data",
    "family": "quadrature-output",
    "axis_a": "A6",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {
    "steady state": "The transient has died out.",
    "cosine reference": "Real part of a positive-frequency complex sinusoid.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"At 2 rad/s a stable real LTI device has an in-phase gain of {n} and a "
        f"quadrature gain of minus 2, i.e. the imaginary part of its frequency "
        f"response is $-2$ using a cosine reference. In steady state with "
        f"dimensionless input $u(t)=3\\cos(2t)$, give the exact real output in sine "
        f"and cosine terms for time in seconds.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t")
    return 3 * n * sp.cos(2 * t) + 6 * sp.sin(2 * t)


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    # Evaluate phasor response at two independent phases and fit real basis coefficients.
    phase = np.array([0.0, 0.9])
    design = np.column_stack((np.cos(phase), np.sin(phase)))
    a, b = np.linalg.solve(design, np.real(3 * (n - 2j) * np.exp(1j * phase)))
    assert all(numbers_match(v, round(v), rtol=0, atol=1e-10) for v in [a, b])
    t = sp.Symbol("t")
    return round(a) * sp.cos(2 * t) + round(b) * sp.sin(2 * t)
