"""Reduced transfer function of a state model with a cancellation.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "State space to transfer function",
    "family": "state-space-cancellation-reduction",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"reduced": "common factors cancelled"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system has $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(0,1)$ and $(-6,-5)$, "
        r"$B=(0,1)^T$ and $C=(2,1)$. Give the transfer function $Y(s)/U(s)$ in reduced form.",
        ((0, 1, -6, -5), (2, 1)),
    )


def solve_symbolic(params):
    import sympy as sp

    (a11, a12, a21, a22), (c1, c2) = params
    s = sp.Symbol("s")
    a = sp.Matrix([[a11, a12], [a21, a22]])
    g = (sp.Matrix([[c1, c2]]) * (s * sp.eye(2) - a).inv() * sp.Matrix([0, 1]))[0]
    return sp.cancel(sp.simplify(g))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    (a11, a12, a21, a22), (c1, c2) = params
    num, den = ss2tf(np.array([[a11, a12], [a21, a22]], float), [[0.0], [1.0]], [[c1, c2]], [[0.0]])
    coeffs = [*num[0], *den]
    assert all(numbers_match(x, round(x), atol=1e-9, rtol=0) for x in coeffs)
    s = sp.Symbol("s")
    return sp.cancel(
        sp.Poly([round(x) for x in num[0]], s).as_expr()
        / sp.Poly([round(x) for x in den], s).as_expr()
    )
