"""Unstable pole count from a Routh column. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Unstable pole count from a Routh column",
    "family": "routh-changes",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "top to bottom": "Descending powers in the ordinary Routh array.",
    "multiplicity": "Count every open-right-half-plane pole.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"For a real continuous-time cubic characteristic polynomial, the complete first "
        f"column of its Routh array, from top to bottom, is $1,{n},-{n + 1},{n}$ in "
        "normalized units. How many characteristic roots have strictly positive real part, "
        "counting multiplicity? Give one integer.",
        n,
    )


def solve_symbolic(n):
    column = [1, n, -n - 1, n]
    return sum(a * b < 0 for a, b in zip(column[:-1], column[1:], strict=True))


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    # For s^3+a*s^2+b*s+c the third entry is b-c/a.
    coeff = [1, n, (-n - 1) + n / n, n]
    roots = np.roots(coeff)
    assert all(numbers_match(abs(np.polyval(coeff, r)), 0, atol=1e-9, rtol=0) for r in roots)
    return int(sum(roots.real > 0))
