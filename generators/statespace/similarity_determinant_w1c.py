"""Determinant is invariant under a change of coordinates.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Similarity transformations",
    "family": "similarity-determinant-w1c",
    "axis_a": "A7",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {
    "change of coordinates": "z = T^{-1} x with T invertible",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system matrix $A$ has rows $(1,2)$ and $(3,4)$. After a change of coordinates "
        r"$z=T^{-1}x$ with an invertible $T$, the new system matrix is $T^{-1}AT$. Give "
        r"$\det(T^{-1}AT)$ exactly.",
        ((1, 2), (3, 4)),
    )


def solve_symbolic(rows):
    import sympy as sp

    return sp.Matrix(rows).det()


def solve_numeric(rows):
    import numpy as np

    from verify._lib.answer import numbers_match

    a = np.array(rows, dtype=float)
    t = np.array([[2.0, 1.0], [1.0, 1.0]])
    d = np.linalg.det(np.linalg.inv(t) @ a @ t)
    assert numbers_match(d, np.prod(np.linalg.eigvals(a)).real, atol=1e-9, rtol=0)
    return round(float(d), 9)
