"""Delay identification from cosine-only measurements. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Delay identification from cosine-only measurements",
    "family": "cosine-delay-classes",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {
    "least nonnegative residues": "Canonical representatives range from zero through eleven.",
    "integer delay": "Delay is measured in complete ticks.",
    "only the output sample": "Cosine samples give real projections only.",
    "modulo 12": "Admissible residues repeat with period twelve.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n >= 2
    return (
        f"A unit-gain discrete delay reproduces its input exactly $d$ ticks later, "
        f"where the integer delay lies in $0\\leq d\\leq {12 * n - 1}$, inclusive. In separate "
        "steady runs apply unit cosines of phase zero at tick zero, at frequencies "
        "$2\\pi/3$ and $\\pi/2$ radians per tick. In each run only the output sample "
        "at tick zero is recorded: respectively $-1/2$ and zero. Which residues modulo 12 "
        "give all admissible delays? Give the complete set of least nonnegative residues "
        "as comma-separated integers in increasing order, enclosed in braces.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # The first probe excludes multiples of three; the second requires odd delays.
    assert 12 * n - 1 >= 11
    return sp.FiniteSet(*(d for d in range(12) if d % 3 != 0 and d % 2 == 1))


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    residues = set()
    for d in range(12 * n):
        first, second = np.cos(-d * np.array([2 * np.pi / 3, np.pi / 2]))
        if numbers_match(first, -0.5, rtol=0, atol=1e-10) and numbers_match(
            second, 0, rtol=0, atol=1e-10
        ):
            residues.add(d % 12)
    return sp.FiniteSet(*residues)
