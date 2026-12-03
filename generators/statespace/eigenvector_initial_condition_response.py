"""Free response from an initial state that lies on an eigenvector: only one mode appears.

Conventions: config/conventions.md.

x(0) = c v with A v = lambda v gives x(t) = c e^{lambda t} v, so x_1(t) = c v_1 e^{lambda t}.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Modes and eigenvectors",
    "family": "eigenvector-initial-condition-response",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"initial state": "initial state"}

# (a0, a1, x0): A rows (0, 1), (-a0, -a1).
CASES = [(2, 3, (1, -2)), (2, 3, (3, -3)), (6, 5, (1, -3)), (6, 5, (2, -4))]


def render(seed):
    assert isinstance(seed, int)
    a0, a1, x0 = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        f"For $\\dot{{x}}=Ax$ with $A$ having rows $(0,1)$ and $({-a0},{-a1})$, and initial "
        f"state $x(0)=({x0[0]},{x0[1]})^{{T}}$, give $x_{{1}}(t)$ for $t\\geq0$ as an expression "
        "in $t$."
    )
    return prompt, (a0, a1, x0)


def solve_symbolic(params):
    import sympy as sp

    a0, a1, x0 = params
    t = sp.Symbol("t", nonnegative=True)
    A = sp.Matrix([[0, 1], [-a0, -a1]])
    x = (A * t).exp() * sp.Matrix(x0)
    return sp.simplify(x[0])


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a0, a1, x0 = params
    A = np.array([[0.0, 1.0], [-a0, -a1]])
    vals, vecs = np.linalg.eig(A)
    # The initial state must be parallel to exactly one eigenvector.
    hits = [i for i in range(2)
            if numbers_match(abs(vecs[0, i] * x0[1] - vecs[1, i] * x0[0]), 0.0,
                             rtol=0, atol=1e-9)]
    assert len(hits) == 1
    lam = vals[hits[0]].real
    sol = solve_ivp(lambda t, x: A @ x, (0, 3), list(map(float, x0)),
                    t_eval=np.linspace(0, 3, 31), rtol=1e-11, atol=1e-13)
    for tv, xv in zip(sol.t, sol.y[0], strict=True):
        assert numbers_match(xv, x0[0] * np.exp(lam * tv), rtol=1e-8, atol=1e-12)
    t = sp.Symbol("t", nonnegative=True)
    return x0[0] * sp.exp(sp.nsimplify(round(lam, 9)) * t)
