"""Gain settings for delay-loop critical-point contacts. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Gain settings for delay-loop critical-point contacts",
    "family": "delay-phase-contacts",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"positive frequencies": "Exclude zero and include the upper endpoint."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "In normalized time a unity negative feedback delay loop has "
        f"$L(s)=(-{n}+2e^{{-s}}+2e^{{-2s}})/m$. For integers $1\\leq m\\leq {n + 4}$, "
        "identify all settings for which the Nyquist curve passes exactly "
        "through $-1$ at some angular frequency $0<\\omega\\leq\\pi$. Use only "
        "those positive frequencies. Give the integer set in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # Imaginary part factors as -2 sin(w)(1+2 cos(w)); w=pi and 2pi/3 qualify.
    return sp.FiniteSet(n, n + 2)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    def base(w):
        return -n + 2 * np.exp(-1j * w) + 2 * np.exp(-2j * w)

    w = brentq(lambda w: base(w).imag, np.pi / 2, 0.9 * np.pi)
    pts = [base(w), base(np.pi)]
    assert all(close(z.imag, 0) and close(z.real, round(z.real)) for z in pts)
    return sp.FiniteSet(*[-round(z.real) for z in pts])
