"""Uniform exponential stability with periodic coefficients. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Uniform exponential stability with periodic coefficients",
    "family": "periodic-envelope",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"uniform": "The same exponential bound applies for every initial time."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"In normalized time an unforced scalar system satisfies $\\dot x=(-1+{n}\\cos "
        f"t)x$. Call it uniformly exponentially stable if some finite $M$ and "
        f"$\\alpha>0$ give $|x(t)|\\leq M e^{{-\\alpha(t-t_0)}}|x(t_0)|$ for every $t\\geq "
        f"t_0$. Is the zero solution uniformly exponentially stable? Answer true or "
        f"false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # Transition magnitude is bounded by exp(2n) times exp(-elapsed).
    return bool(sp.exp(2 * n).is_finite)


def solve_numeric(n):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    mu = solve_ivp(
        lambda t, x: (-1 + n * np.cos(t)) * x, (0, 2 * np.pi), [1.0], rtol=1e-10, atol=1e-13
    ).y[0, -1]
    assert numbers_match(mu, np.exp(-2 * np.pi), rtol=1e-7, atol=1e-12)
    return bool(abs(mu) < 1)
