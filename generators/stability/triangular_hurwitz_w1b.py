"""Hurwitz test of an upper-triangular state matrix.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Eigenvalue stability test",
    "family": "triangular-hurwitz-claim-w1b",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {"open left half-plane": "real part strictly negative"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A closed-loop state matrix $A$ has rows $(-1,10)$ and $(0,-2)$. True or "
        r"false: every eigenvalue of $A$ lies in the open left half-plane, so $\dot "
        r"x=Ax$ is asymptotically stable. Answer true or false.",
        (-1, 10, -2),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, d = params
    return all(sp.re(e) < 0 for e in sp.Matrix([[a, b], [0, d]]).eigenvals())


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a11, a12, a22 = params
    a = np.array([[a11, a12], [0.0, a22]])
    sol = solve_ivp(lambda t, x: a @ x, (0, 40), [1.0, 1.0], rtol=1e-10, atol=1e-12)
    assert numbers_match(np.linalg.norm(sol.y[:, -1]), 0.0, atol=1e-6, rtol=0)
    return bool(max(np.linalg.eigvals(a).real) < 0)
