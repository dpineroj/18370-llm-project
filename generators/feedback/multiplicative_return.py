"""Multiplicative plant uncertainty and return difference. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Multiplicative plant uncertainty and return difference",
    "family": "multiplicative-return",
    "axis_a": "A10",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"nominal return difference": "One plus the nominal loop transfer."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized unity negative feedback system has nominal loop "
        f"$L(s)={n}/s$ and actual loop $L(s)(1+d)$ with scalar perturbation $d$. "
        "Divide the actual return difference by the nominal return difference to "
        "obtain $1+d M(s)$. Give the exact rational coefficient $M(s)$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    return n / (s + n)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    s = sp.Symbol("s")
    p = np.array([1.0, 3.0])
    nominal = 1 + n / p
    varied = 1 + (1 + 0.5) * n / p
    m = (varied / nominal - 1) / 0.5
    slope, bias = np.polyfit(p, 1 / m, 1)
    assert close(bias, 1) and close(1 / slope, round(1 / slope))
    return round(1 / slope) / (s + round(1 / slope))
