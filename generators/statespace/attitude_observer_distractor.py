"""Observer gain for a double integrator behind an irrelevant spacecraft preamble.

Conventions: config/conventions.md. Pilot style D (distractor context first).
"""

META = {
    "target_section": "q3",
    "topic": "Observer design by pole placement",
    "family": "distractor-attitude-observer",
    "axis_a": "A7",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "observer": "xhat' = A xhat + B u + L (y - C xhat)",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A small satellite carries a reaction wheel with inertia $0.002$ kg m$^2$, a star "
        r"tracker accurate to 5 arcseconds and a magnetometer used only for detumbling; its "
        r"bus voltage is 28 V. For single-axis fine pointing, the normalized attitude model "
        r"is $\dot x_1=x_2$, $\dot x_2=u$, with measurement $y=x_1$. An observer "
        r"$\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ is to be designed with gain "
        r"$L=(l_1,l_2)^T$ so that the error dynamics have eigenvalues exactly $-4$ and $-5$. "
        r"The wheel, tracker, magnetometer and bus figures are not needed. Report the ordered "
        r"pair $(l_1,l_2)$. Give exact values.",
        (4, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b = params
    s, l1, l2 = sp.symbols("s l1 l2")
    err = sp.Matrix([[0, 1], [0, 0]]) - sp.Matrix([l1, l2]) * sp.Matrix([[1, 0]])
    coeffs = sp.Poly((s * sp.eye(2) - err).det() - (s + a) * (s + b), s).all_coeffs()
    sol = sp.solve(coeffs, [l1, l2], dict=True)[0]
    return sp.Tuple(sol[l1], sol[l2])


def solve_numeric(params):
    import numpy as np
    from scipy.signal import place_poles

    from verify._lib.answer import numbers_match

    a, b = params
    amat = np.array([[0.0, 1.0], [0.0, 0.0]])
    cmat = np.array([[1.0, 0.0]])
    gain = place_poles(amat.T, cmat.T, [-a, -b]).gain_matrix.T
    eig = sorted(np.linalg.eigvals(amat - gain @ cmat).real)
    assert numbers_match(eig[0], -b, atol=1e-9, rtol=0)
    return (float(gain[0, 0]), float(gain[1, 0]))
