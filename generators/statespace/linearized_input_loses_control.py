"""Linearize a nonlinear model about an equilibrium, then decide controllability.

Conventions: config/conventions.md.

x1' = x2, x2' = -c x2 + u cos(x1). With u = 0 every (theta, 0) is an equilibrium; the
linearization is A = [[0, 1], [0, -c]], B = [0, cos theta]^T, controllable iff cos theta != 0.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Linearization and controllability",
    "family": "linearized-input-loses-control",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"controllable": "controllable"}

ANGLES = {0: "0", 1: "\\pi/2", 2: "\\pi/3", 3: "\\pi", 4: "3\\pi/2"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    k = rng.randrange(len(ANGLES))
    c = rng.choice([1, 2, 3])
    damp = "x_{2}" if c == 1 else f"{c}x_{{2}}"
    prompt = (
        f"The system $\\dot{{x}}_{{1}}=x_{{2}}$, $\\dot{{x}}_{{2}}=-{damp}+u\\cos x_{{1}}$ is "
        f"linearized about the equilibrium $x_{{1}}={ANGLES[k]}$, $x_{{2}}=0$, $u=0$. Is the "
        "linearized model controllable? Answer true or false."
    )
    return prompt, (k, c)


def _theta(k):
    import sympy as sp

    return {0: 0, 1: sp.pi / 2, 2: sp.pi / 3, 3: sp.pi, 4: 3 * sp.pi / 2}[k]


def solve_symbolic(params):
    import sympy as sp

    k, c = params
    x1, x2, u = sp.symbols("x1 x2 u")
    f = sp.Matrix([x2, -c * x2 + u * sp.cos(x1)])
    point = {x1: _theta(k), x2: 0, u: 0}
    assert f.subs(point) == sp.zeros(2, 1)
    A = f.jacobian([x1, x2]).subs(point)
    B = f.jacobian([u]).subs(point)
    return bool(sp.Matrix.hstack(B, A * B).rank() == 2)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    k, c = params
    theta = float(_theta(k))
    h = 1e-6

    def f(x, u):
        return np.array([x[1], -c * x[1] + u * np.cos(x[0])])

    x0 = np.array([theta, 0.0])
    A = np.column_stack([(f(x0 + h * e, 0.0) - f(x0 - h * e, 0.0)) / (2 * h)
                         for e in np.eye(2)])
    B = ((f(x0, h) - f(x0, -h)) / (2 * h)).reshape(2, 1)
    assert numbers_match(A[1, 1], -c, rtol=1e-8, atol=0)
    ctrb = np.hstack([B, A @ B])
    return bool(np.linalg.matrix_rank(ctrb, tol=1e-6) == 2)
