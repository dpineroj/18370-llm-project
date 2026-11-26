"""Invariant state direction. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Invariant state direction",
    "family": "invariant-line",
    "axis_a": "A7",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "unforced": "Use only the autonomous vector field.",
    "positive slope": "Only lines with positive slope are admissible.",
}


def render(seed):
    n = Random(seed).randint(4, 8)
    assert 4 <= n <= 8
    return (
        f"An unforced normalized system obeys $\\dot x_1=x_2$, $\\dot "
        f"x_2={2 * n}x_1+{n - 2}x_2$. For which positive slope $m$ is $x_2=m x_1$ an "
        f"invariant line for all initial states on that line? Give the exact $m$.",
        n,
    )


def solve_symbolic(n):
    # Tangency requires m?-(n-2)m-2n=(m-n)(m+2)=0.
    return n


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    a = np.array([[0, 1], [2 * n, n - 2]])
    _, vecs = np.linalg.eig(a)
    slopes = vecs[1] / vecs[0]
    assert numbers_match(min(slopes), -2, rtol=0, atol=1e-10)
    return max(slopes)
