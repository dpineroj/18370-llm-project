"""Repeated estimation-error eigenvalue of an observer.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Observer error dynamics",
    "family": "observer-repeated-error-pole-w1c",
    "axis_a": "A7",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "estimation error": "e = x - xhat obeys e' = (A - L C) e",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An oscillator $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-1,0)$ is measured by "
        r"$y=x_1$. An observer with gain $L=(4,3)^T$ gives estimation error dynamics $\dot "
        r"e=(A-LC)e$ with $C=(1,0)$. The error matrix has a repeated eigenvalue. Give it "
        r"exactly.",
        ((0, 1, -1, 0), (4, 3)),
    )


def solve_symbolic(params):
    import sympy as sp

    (a11, a12, a21, a22), (l1, l2) = params
    m = sp.Matrix([[a11, a12], [a21, a22]]) - sp.Matrix([l1, l2]) * sp.Matrix([[1, 0]])
    eig = list(m.eigenvals())
    assert len(eig) == 1
    return eig[0]


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    (a11, a12, a21, a22), (l1, l2) = params
    m = np.array([[a11 - l1, a12], [a21 - l2, a22]], dtype=float)
    tr, det = np.trace(m), np.linalg.det(m)
    assert numbers_match(tr**2 - 4 * det, 0.0, atol=1e-9, rtol=0)
    return tr / 2
