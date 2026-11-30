"""Output row of the controllable canonical realization.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Canonical forms",
    "family": "controllable-canonical-output-row-w1c",
    "axis_a": "A7",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "controllable canonical form": "A rows (0,1),(-a0,-a1), B=(0,1)^T",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Realize $G(s)=\dfrac{2s+1}{s^2+4s+7}$ in controllable canonical form, with $A$ "
        r"having rows $(0,1)$ and $(-a_0,-a_1)$, $B=(0,1)^T$ and $y=c_0x_1+c_1x_2$. Report "
        r"the ordered pair $(c_0,c_1)$. Give exact values.",
        ((2, 1), (4, 7)),
    )


def solve_symbolic(params):
    import sympy as sp

    (n1, n0), (a1, a0) = params
    c0, c1, s = sp.symbols("c0 c1 s")
    a = sp.Matrix([[0, 1], [-a0, -a1]])
    g = (sp.Matrix([[c0, c1]]) * (s * sp.eye(2) - a).inv() * sp.Matrix([0, 1]))[0]
    num = sp.Poly(sp.numer(sp.together(g)), s)
    sol = sp.solve([num.coeff_monomial(s) - n1, num.coeff_monomial(1) - n0], [c0, c1])
    return sp.Tuple(sol[c0], sol[c1])


def solve_numeric(params):
    import numpy as np
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    (n1, n0), (a1, a0) = params
    # Try the canonical guess and confirm by converting back to a transfer function.
    c = np.array([[n0, n1]], dtype=float)
    num, den = ss2tf(np.array([[0, 1], [-a0, -a1]], float), [[0.0], [1.0]], c, [[0.0]])
    assert numbers_match(num[0][-1], n0, atol=1e-9, rtol=0)
    assert numbers_match(num[0][-2], n1, atol=1e-9, rtol=0)
    return (float(c[0, 0]), float(c[0, 1]))
