"""Crossover displacement along a fixed loop slope. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Crossover displacement along a fixed loop slope",
    "family": "crossover-scaling",
    "axis_a": "A6",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"angular frequency": "Use rad/s."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A servo has normalized open-loop transfer $L(s)={n}g/s^2$, with scalar "
        "gain multiplier $g>0$ and angular frequency in rad/s. Give the unique "
        "positive unity-magnitude crossover frequency as an exact expression in "
        "$g$, allowing square roots.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    g = sp.Symbol("g", positive=True)
    return sp.sqrt(n * g)


def solve_numeric(n):
    from functools import partial

    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    g = sp.Symbol("g", positive=True)
    vals = [brentq(lambda w, k=k: abs(n * k / (1j * w) ** 2) - 1, 0.1, 20) for k in (1, 4)]
    assert close(vals[1] / vals[0], 2)
    return sp.sqrt(round(vals[0] ** 2) * g)
