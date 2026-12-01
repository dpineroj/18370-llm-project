"""Decide whether a 2x2 state matrix is diagonalizable (two independent eigenvectors).

Conventions: config/conventions.md.

Upper-triangular A = [[a, c], [0, d]]: distinct eigenvalues (a != d) -> diagonalizable;
a = d with c != 0 -> Jordan block, not diagonalizable; a = d with c = 0 -> already diagonal.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Eigenvectors and diagonalization",
    "family": "state-matrix-diagonalizable-decision",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"linearly independent eigenvectors": "linearly independent eigenvectors"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a = rng.choice([-3, -2, -1, 1, 2])
    kind = seed % 3
    d = a if kind in (0, 2) else a + rng.choice([1, 2, -1])
    c = 0 if kind == 2 else rng.choice([1, 2, -1, 3])

    def term(k, v, first=False):
        if k == 0:
            return ""
        mag = "" if abs(k) == 1 else str(abs(k))
        return ("-" if k < 0 else ("" if first else "+")) + mag + v

    r1 = term(a, "x_{1}", True) + term(c, "x_{2}")
    r2 = term(d, "x_{2}", True)
    prompt = (
        f"Is the state matrix of the system $\\dot x_{{1}}={r1}$, $\\dot x_{{2}}={r2}$ "
        "diagonalizable by a similarity transformation (that is, does it have two linearly "
        "independent eigenvectors)? Answer true or false."
    )
    return prompt, (a, c, d)


def solve_symbolic(params):
    import sympy as sp

    a, c, d = params
    return bool(sp.Matrix([[a, c], [0, d]]).is_diagonalizable())


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, c, d = params
    m = np.array([[a, c], [0, d]], dtype=float)
    # Independent route: geometric multiplicity from the rank of A - lambda I.
    total = 0
    for lam in sorted(set(np.round(np.linalg.eigvals(m).real, 9))):
        total += 2 - np.linalg.matrix_rank(m - lam * np.eye(2), tol=1e-9)
    assert numbers_match(float(total) <= 2, True, rtol=0, atol=0)
    return bool(total == 2)
