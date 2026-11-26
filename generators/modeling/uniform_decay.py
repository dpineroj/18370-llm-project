"""Local exponential bound for a nonlinear equilibrium. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Local exponential bound for a nonlinear equilibrium",
    "family": "uniform-decay",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "unforced": "Autonomous scalar dynamics.",
    "for all sufficiently small": "Constants are uniform over the initial states.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"An unforced scalar system in normalized units obeys $\\dot x=-{n}x^3$. "
        "At the equilibrium zero take $V=x^2$. Does there exist a single constant "
        "$c>0$ such that $\\dot V\\leq-cV$ for all sufficiently small nonzero real "
        "states? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    x = sp.Symbol("x", positive=True)
    v = x * x
    rate = sp.cancel(-sp.diff(v, x) * (-n * x**3) / v)
    return bool(sp.limit(rate, x, 0) > 0)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    # Use the exact flow to estimate the normalized initial decay rate at two scales.
    def rate(x):
        # y=x/sqrt(1+2*n*x**2*t); complex-step differentiates its normalized energy.
        t = 1e-16j
        return -((x / np.sqrt(1 + 2 * n * x * x * t)) ** 2).imag / (t.imag * x * x)

    ratio = rate(0.01) / rate(0.1)
    assert numbers_match(ratio, 0.01, atol=1e-12, rtol=0)
    # Homogeneity makes the same reduction repeat under each tenfold rescaling.
    return bool(ratio >= 1)
