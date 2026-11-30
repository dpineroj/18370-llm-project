"""Entry of the Lyapunov matrix for a stable second-order system.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Lyapunov equation",
    "family": "lyapunov-matrix-entry-w1b",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"Lyapunov equation": "A^T P + P A = -I with P symmetric"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, let $P$ be the "
        r"symmetric solution of the Lyapunov equation $A^TP+PA=-I$. Give the exact "
        r"value of the entry $P_{11}$ (first row, first column).",
        (-2, -3),
    )


def solve_symbolic(params):
    import sympy as sp

    a21, a22 = params
    p11, p12, p22 = sp.symbols("p11 p12 p22")
    a = sp.Matrix([[0, 1], [a21, a22]])
    p = sp.Matrix([[p11, p12], [p12, p22]])
    sol = sp.solve(list(a.T * p + p * a + sp.eye(2)), [p11, p12, p22], dict=True)[0]
    return sol[p11]


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import solve_continuous_lyapunov

    from verify._lib.answer import numbers_match

    a21, a22 = params
    a = np.array([[0.0, 1.0], [a21, a22]])
    p = solve_continuous_lyapunov(a.T, -np.eye(2))
    assert numbers_match(np.max(np.abs(a.T @ p + p @ a + np.eye(2))), 0.0, atol=1e-12, rtol=0)
    return float(p[0, 0])
