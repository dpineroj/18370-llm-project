"""Recover A from a given state transition matrix, then give the transfer function.

Conventions: config/conventions.md.

A = d/dt e^{At} at t = 0; with B = (0, 1)^T and y = x_1 the transfer function is
C (sI - A)^{-1} B.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "State transition matrix",
    "family": "transition-matrix-to-tf",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"state transition matrix": "state transition matrix"}

POLES = [(1, 2), (1, 3), (2, 3), (1, 4)]


def _phi(p, q, t):
    """e^{At} for the companion matrix with eigenvalues -p, -q (p < q)."""
    import sympy as sp

    s = sp.Symbol("s")
    A = sp.Matrix([[0, 1], [-p * q, -(p + q)]])
    return sp.simplify(sp.inverse_laplace_transform((s * sp.eye(2) - A).inv(), s, t)), A


def _tex(expr):
    import sympy as sp

    return sp.latex(sp.expand(expr)).replace("\\cdot", "")


def render(seed):
    assert isinstance(seed, int)
    import sympy as sp

    p, q = POLES[Random(seed).randrange(len(POLES))]
    t = sp.Symbol("t", positive=True)
    phi, _ = _phi(p, q, t)
    rows = [f"$({_tex(phi[i, 0])},\\ {_tex(phi[i, 1])})$" for i in range(2)]
    prompt = (
        "A two-state system $\\dot{x}=Ax+Bu$, $y=x_{1}$, with $B=(0,1)^{T}$, has state "
        f"transition matrix $e^{{At}}$ with first row {rows[0]} and second row {rows[1]} for "
        "$t\\geq0$. Give the transfer function from $u$ to $y$ as an expression in $s$."
    )
    return prompt, (p, q)


def solve_symbolic(params):
    import sympy as sp

    p, q = params
    t = sp.Symbol("t", positive=True)
    s = sp.Symbol("s")
    phi, _ = _phi(p, q, t)
    A = sp.simplify(sp.diff(phi, t).subs(t, 0))
    B = sp.Matrix([0, 1])
    C = sp.Matrix([[1, 0]])
    return sp.factor(sp.cancel((C * (s * sp.eye(2) - A).inv() * B)[0]))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.linalg import expm, logm

    from verify._lib.answer import numbers_match

    p, q = params
    t = sp.Symbol("t", positive=True)
    s = sp.Symbol("s")
    phi, _ = _phi(p, q, t)
    # Recover A as logm(e^{A h}) / h from the printed matrix at one time instant.
    h = 0.3
    m = np.array(phi.subs(t, h).evalf(30), dtype=float)
    A = np.real(logm(m)) / h
    assert numbers_match(float(np.max(np.abs(expm(A * h) - m))), 0.0, rtol=0, atol=1e-12)
    a = np.round(A, 9)
    den = s**2 -sp.nsimplify(a[0, 0] + a[1, 1]) * s + sp.nsimplify(round(np.linalg.det(a), 9))
    # y = x1, B = e2: C adj(sI - A) B = A[0, 1] for this structure.
    num = sp.nsimplify(a[0, 1])
    return sp.factor(num / den)
