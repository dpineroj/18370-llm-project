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
    "choices": ["A", "B", "C"],
}
CONVENTIONS = {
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
        "give all admissible delays? A: 1 and 5. B: 1, 5, 7 and 11. C: 1 and 11. "
        "Give the letter of the exact set.",
        n,
    )


def solve_symbolic(n):
    # cos(2pi*d/3)=-1/2 excludes multiples of three. cos(pi*d/2)=0 requires odd d.
    possible = {d % 12 for d in range(12 * n) if d % 3 != 0 and d % 2 == 1}
    choices = {"A": {1, 5}, "B": {1, 5, 7, 11}, "C": {1, 11}}
    return next(key for key, residues in choices.items() if residues == possible)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    possible = set()
    for d in range(12 * n):
        if numbers_match(np.cos(-2 * np.pi * d / 3), -0.5, rtol=0, atol=1e-10) and numbers_match(
            np.cos(-np.pi * d / 2), 0, rtol=0, atol=1e-10
        ):
            possible.add(d % 12)
    return next(
        k for k, v in {"A": {1, 5}, "B": {1, 5, 7, 11}, "C": {1, 11}}.items() if v == possible
    )
