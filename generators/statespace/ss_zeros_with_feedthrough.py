"""Transfer-function zeros of a companion-form model with direct feedthrough D = 1.

Conventions: config/conventions.md.

G = (c1 s + c0)/(s^2 + a1 s + a0) + 1 has numerator s^2 + (a1 + c1) s + (a0 + c0); the cases
give two distinct real zeros that cancel no pole.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Zeros of a state-space model",
    "family": "ss-zeros-with-feedthrough",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"transfer function": "transfer function"}

# (a0, a1, c0, c1): A rows (0, 1), (-a0, -a1); C = (c0, c1).
CASES = [(2, 3, 10, 4), (6, 5, 14, 4), (0, 1, 6, 4), (3, 4, -3, -2)]


def render(seed):
    assert isinstance(seed, int)
    a0, a1, c0, c1 = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        "The system $\\dot{x}=Ax+Bu$, $y=Cx+Du$ has $A$ with rows "
        f"$(0,1)$ and $({-a0},{-a1})$, $B=(0,1)^{{T}}$, $C=({c0},{c1})$ and $D=1$. Give the zeros "
        "of its transfer function from $u$ to $y$ as an ordered pair $(z_{1},z_{2})$ with "
        "$z_{1}<z_{2}$."
    )
    return prompt, (a0, a1, c0, c1)


def solve_symbolic(params):
    import sympy as sp

    a0, a1, c0, c1 = params
    s = sp.Symbol("s")
    A = sp.Matrix([[0, 1], [-a0, -a1]])
    B = sp.Matrix([0, 1])
    C = sp.Matrix([[c0, c1]])
    # Rosenbrock system matrix: zeros are the roots of its determinant.
    P = sp.Matrix.vstack(sp.Matrix.hstack(s * sp.eye(2) - A, -B),
                         sp.Matrix.hstack(C, sp.Matrix([[1]])))
    zeros = sorted(sp.solve(sp.expand(P.det()), s))
    poles = sp.solve(sp.det(s * sp.eye(2) - A), s)
    assert len(zeros) == 2 and not set(zeros) & set(poles)
    return tuple(zeros)


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    a0, a1, c0, c1 = params
    num, den = ss2tf(np.array([[0.0, 1.0], [-a0, -a1]]), np.array([[0.0], [1.0]]),
                     np.array([[c0, c1]], dtype=float), np.array([[1.0]]))
    zeros = np.sort(np.roots(num[0]).real)
    for z in zeros:
        assert numbers_match(abs(np.polyval(num[0], z)), 0.0, rtol=0, atol=1e-9)
        assert all(abs(z - p) > 1e-6 for p in np.roots(den))
    return tuple(sp.nsimplify(round(float(z), 9)) for z in zeros)
