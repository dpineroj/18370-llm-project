"""Input-vector values that make a pair uncontrollable.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Controllability",
    "family": "ctrb-loss-input-values-w1c",
    "axis_a": "A7",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "uncontrollable": "rank of [B, AB] below 2",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system $\dot x=Ax+Bu$ has $A$ with rows $(0,1)$ and $(-2,-3)$ and $B=(1,b)^T$ "
        r"with real $b$. For which values of $b$ is the pair uncontrollable? Give the "
        r"complete set of such $b$ in increasing order.",
        (-2, -3),
    )


def solve_symbolic(params):
    import sympy as sp

    a21, a22 = params
    b = sp.Symbol("b")
    a = sp.Matrix([[0, 1], [a21, a22]])
    bm = sp.Matrix([1, b])
    return sp.FiniteSet(*sp.solve(sp.Matrix.hstack(bm, a * bm).det(), b))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    a21, a22 = params
    a = np.array([[0.0, 1.0], [a21, a22]])
    # Uncontrollable iff B is an eigenvector of A: B = (1, b) with b = eigenvalue.
    vals = sorted(np.linalg.eigvals(a).real)
    for v in vals:
        bm = np.array([1.0, v])
        assert numbers_match(
            abs(np.linalg.det(np.column_stack([bm, a @ bm]))), 0.0, atol=1e-9, rtol=0
        )
    return sp.FiniteSet(*[sp.Integer(round(v)) for v in vals])
