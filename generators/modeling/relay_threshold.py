"""Describing functions of a physical relay. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Describing functions of a physical relay",
    "family": "relay-threshold",
    "axis_a": "A10",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"harmonic balance": "Use the stated single-harmonic approximation only."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized relay actuator has dead zone $d={n}$ and describing function "
        f"$N(A)=4\\sqrt{{1-(d/A)^2}}/(\\pi A)$ for sinusoid amplitude $A>d$. At the only "
        f"eligible phase crossing the plant gain is $-k$, $k>0$. Under harmonic "
        f"balance the amplitude equation is $kN(A)=1$. Give the exact least "
        f"admissible $k$, allowing $\\pi$ and including tangency.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.pi * n / 2


def solve_numeric(n):
    from fractions import Fraction

    import numpy as np
    import sympy as sp
    from scipy.optimize import minimize_scalar

    from verify._lib.answer import numbers_match

    peak = minimize_scalar(
        lambda x: -4 * np.sqrt(1 - (n / x) ** 2) / (np.pi * x), bounds=(n, 4 * n), method="bounded"
    )
    k = -1 / peak.fun
    r = Fraction(float(k / np.pi)).limit_denominator(100)
    assert numbers_match(k, float(r) * np.pi, atol=1e-8, rtol=0)
    return sp.Rational(r) * sp.pi
