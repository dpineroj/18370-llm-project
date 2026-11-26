"""Counting finite closed-loop zeros. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Counting finite closed-loop zeros",
    "family": "loop-zero-count",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"coprime": "The open-loop numerator and denominator have no common factors."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A unity negative feedback servo has a strictly proper coprime open-loop "
        f"transfer with {n} finite zeros counting multiplicity. The reference "
        "enters only at the error summing junction. Give the number of finite "
        "zeros of the reference-to-output transfer, counting multiplicity, as "
        "one integer.",
        n,
    )


def solve_symbolic(n):
    return n


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    s = sp.Symbol("s")
    b = (s + 2) ** n
    a = (s + 1) ** (n + 1)
    num, den = sp.fraction(sp.cancel(b / (a + b)))
    count = sp.degree(num, s)
    assert close(float(sp.degree(den, s)), n + 1)
    return int(count)
