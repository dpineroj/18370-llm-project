"""An entry of the state-transition matrix.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "State-transition matrix",
    "family": "transition-matrix-entry-w1c",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "state-transition matrix": "e^{At}",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, give the (1,2) entry "
        r"(row 1, column 2) of the state-transition matrix $e^{At}$ as an exact function of "
        r"$t$.",
        (-2, -3),
    )


def solve_symbolic(params):
    import sympy as sp

    a21, a22 = params
    t = sp.Symbol("t", positive=True)
    return sp.simplify((sp.Matrix([[0, 1], [a21, a22]]) * t).exp()[0, 1])


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    a21, a22 = params
    a = np.array([[0.0, 1.0], [a21, a22]])
    # Fit c1 e^{-t} + c2 e^{-2t} from two numeric samples, then confirm at a third time.
    lam = sorted(np.linalg.eigvals(a).real)
    ts = np.array([0.3, 1.1])
    vals = [expm(a * x)[0, 1] for x in ts]
    m = np.array([[np.exp(lam[0] * x), np.exp(lam[1] * x)] for x in ts])
    c = np.linalg.solve(m, vals)
    assert numbers_match(
        c[0] * np.exp(lam[0] * 2) + c[1] * np.exp(lam[1] * 2), expm(a * 2)[0, 1], atol=1e-10, rtol=0
    )
    t = sp.Symbol("t", positive=True)
    return sum(
        sp.Integer(round(ci)) * sp.exp(sp.Integer(round(li)) * t)
        for ci, li in zip(c, lam, strict=True)
    )
