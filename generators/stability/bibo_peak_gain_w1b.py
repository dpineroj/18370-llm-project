"""Worst-case output bound (L1 norm) of a stable system.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "BIBO stability gain",
    "family": "bibo-peak-gain-w1b",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "bounded input": "|u(t)| <= 1 for all t",
    "zero initial conditions": "zero-state response",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system with zero initial conditions has transfer function "
        r"$G(s)=\dfrac{1}{(s+1)^2}$. Every bounded input with $|u(t)|\leq 1$ for all "
        r"$t$ produces an output with $|y(t)|\leq M$ for all $t$. Give the smallest "
        r"such constant $M$ exactly.",
        1,
    )


def solve_symbolic(p):
    import sympy as sp

    t = sp.Symbol("t", positive=True)
    return sp.integrate(sp.Abs(t * sp.exp(-p * t)), (t, 0, sp.oo))


def solve_numeric(p):
    import numpy as np
    from scipy.integrate import quad

    from verify._lib.answer import numbers_match

    val, err = quad(lambda t: abs(t * np.exp(-p * t)), 0, np.inf, epsabs=1e-14, epsrel=1e-14)
    assert numbers_match(err, 0.0, atol=1e-8, rtol=0)
    return val
