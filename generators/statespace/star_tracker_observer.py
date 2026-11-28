"""Observer gains for a double-integrator attitude axis, with distractor context.

Conventions: config/conventions.md. Pilot style D (distractor preamble, decisive data mid-question).
"""

META = {
    "target_section": "q3",
    "topic": "Observer design by pole placement",
    "family": "star-tracker-observer",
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
        r"A small satellite carries a reaction wheel of inertia $2\times10^{-3}$ "
        r"kg m$^2$ and a star tracker accurate to $5$ arcseconds that updates at "
        r"$10$ Hz; the attitude controller itself was designed separately and is "
        r"not part of this question. In normalized units one attitude axis is "
        r"modeled as $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(0,1)$ and "
        r"$(0,0)$, $B=(0,1)^T$ and $C=(1,0)$. A full-order observer "
        r"$\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ with $L=(l_1,l_2)^T$ must place "
        r"both estimation-error eigenvalues at $-4$ and $-5$. Report the ordered "
        r"pair $(l_1,l_2)$. Give exact values.",
        (4, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    p1, p2 = params
    s, l1, l2 = sp.symbols("s l1 l2")
    a = sp.Matrix([[0, 1], [0, 0]])
    c = sp.Matrix([[1, 0]])
    err = a - sp.Matrix([l1, l2]) * c
    char = sp.Poly((s * sp.eye(2) - err).det(), s).all_coeffs()
    target = sp.Poly((s + p1) * (s + p2), s).all_coeffs()
    sol = sp.solve([x - y for x, y in zip(char, target, strict=True)], [l1, l2], dict=True)[0]
    return sp.Tuple(sol[l1], sol[l2])


def solve_numeric(params):
    import numpy as np
    from scipy.signal import place_poles

    from verify._lib.answer import numbers_match

    p1, p2 = params
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    c = np.array([[1.0, 0.0]])
    gain = place_poles(a.T, c.T, [-p1, -p2]).gain_matrix.T  # duality
    eig = np.sort(np.linalg.eigvals(a - gain @ c).real)
    assert numbers_match(eig[0], -p2, atol=1e-9, rtol=0)
    return (float(gain[0, 0]), float(gain[1, 0]))
