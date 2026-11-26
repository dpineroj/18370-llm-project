"""Implicit geometry of curved locus branches. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Implicit geometry of curved locus branches",
    "family": "circular-arc",
    "axis_a": "A5",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"positive real gain": "The gain must have zero imaginary part."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized unity negative feedback loop has $L(s)=K(s+{n})/s^2$, "
        "with positive real gain. Write a nonreal locus point as $s=x+jy$. "
        "Eliminate $K$ using the root-locus angle condition. Give $y^2$ as an "
        "exact polynomial in $x$ on the nonreal branches.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    x = sp.Symbol("x")
    return -x * x - 2 * n * x


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    x = sp.Symbol("x")
    gains = np.array([1.0, 2.0, 3.0])
    pts = [np.roots([1, k, k * n])[0] for k in gains]
    coeff = np.polyfit([z.real for z in pts], [z.imag**2 for z in pts], 2)
    assert all(close(v, round(v)) for v in coeff)
    return sum(round(v) * x ** (2 - i) for i, v in enumerate(coeff))
