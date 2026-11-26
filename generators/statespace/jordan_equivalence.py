"""Similarity of repeated-pole models. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Similarity of repeated-pole models",
    "family": "jordan-equivalence",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"invertible": "Time-independent nonsingular state coordinate transformation."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"An unforced normalized two-state model obeys $\\dot x_1=-{n}x_1+x_2$, $\\dot "
        f"x_2=-{n}x_2$. A second model obeys $\\dot z_i=-{n}z_i$ for both states. "
        f"Can an invertible constant linear change of state coordinates transform the "
        f"first dynamics into the second? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # Scalar matrices are fixed by conjugation; the first matrix is nonscalar.
    return sp.Matrix([[-n, 1], [0, -n]]) == -n * sp.eye(2)


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    A = np.array([[-n, 1], [0, -n]])
    # Every vector in the second flow scales by the same factor after unit time.
    residual = expm(A) - np.exp(-n) * np.eye(2)
    return numbers_match(float(np.linalg.norm(residual)), 0, rtol=0, atol=1e-10)
