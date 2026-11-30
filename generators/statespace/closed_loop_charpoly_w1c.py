"""Closed-loop characteristic polynomial under state feedback.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "State feedback",
    "family": "state-feedback-charpoly-w1c",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {
    "state feedback": "u = -K x",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A double integrator $\dot x_1=x_2$, $\dot x_2=u$ is controlled by state feedback "
        r"$u=-2x_1-3x_2$. Give the closed-loop characteristic polynomial in $s$, monic.",
        (2, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    k1, k2 = params
    s = sp.Symbol("s")
    a = sp.Matrix([[0, 1], [-k1, -k2]])
    return sp.expand((s * sp.eye(2) - a).det())


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    k1, k2 = params
    coeffs = np.poly(np.array([[0.0, 1.0], [-k1, -k2]]))
    assert all(numbers_match(c, round(c), atol=1e-9, rtol=0) for c in coeffs)
    return sp.Poly([round(c) for c in coeffs], sp.Symbol("s")).as_expr()
