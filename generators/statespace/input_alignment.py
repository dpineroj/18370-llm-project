"""Exceptional actuator direction. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Exceptional actuator direction",
    "family": "input-alignment",
    "axis_a": "A7",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "unconstrained real input": "Reachability from zero uses arbitrary scalar inputs.",
    "positive": "Only positive actuator slopes are eligible.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"In normalized continuous time, $\\dot x_1=-{n}x_1+x_2+u$ and "
        f"$\\dot x_2=-x_2+g u$. From the zero state, the same unconstrained real input "
        "$u$ drives both equations. For which positive real $g$ does the reachable "
        "subspace have dimension less than two? Give the exact exceptional value.",
        n,
    )


def solve_symbolic(n):
    # det[B, AB]=g(n-1-g); g=0 is outside the domain.
    return n - 1


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import eig

    from verify._lib.answer import numbers_match

    _, left = eig([[-n, 1], [0, -1]], left=True, right=False)
    slopes = [-v[0] / v[1] for v in left.T if abs(v[1]) > 1e-10 and -v[0] / v[1] > 1e-9]
    assert len(slopes) == 1 and numbers_match(
        np.linalg.det(np.column_stack(([1, slopes[0]], [-n + slopes[0], -slopes[0]]))),
        0,
        rtol=0,
        atol=1e-9,
    )
    return slopes[0]
