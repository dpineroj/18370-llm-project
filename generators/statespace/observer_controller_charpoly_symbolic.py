"""Closed-loop characteristic polynomial of observer-based state feedback (separation), symbolic.

Conventions: config/conventions.md.

Plant x1' = x2, x2' = -w x1 + u (w = 0 double integrator, w = 1 oscillator), y = x1,
u = -K xhat, observer gain L. In (x, e) coordinates the matrix is block triangular, so the
polynomial is det(sI - A + BK) det(sI - A + LC) = (s^2 + k2 s + w + k1)(s^2 + l1 s + w + l2).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Observer-based state feedback",
    "family": "observer-controller-charpoly-symbolic",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"full-order observer": "full-order observer"}


def render(seed):
    assert isinstance(seed, int)
    w = Random(seed).choice([0, 1])
    eq2 = "\\dot x_{2}=u" if w == 0 else "\\dot x_{2}=-x_{1}+u"
    name = "double integrator" if w == 0 else "oscillator"
    prompt = (
        f"For the {name} $\\dot x_{{1}}=x_{{2}}$, ${eq2}$ with measurement $y=x_{{1}}$, the "
        "control $u=-k_{1}\\hat x_{1}-k_{2}\\hat x_{2}$ uses the estimate produced by the "
        "full-order observer $\\dot{\\hat x}=A\\hat x+Bu+L(y-\\hat x_{1})$ with gain "
        "$L=(\\ell_{1},\\ell_{2})^{T}$. Give the characteristic polynomial of the complete "
        "four-state closed-loop system (plant plus observer), expanded in $s$, as an expression "
        "in $s$, $k_{1}$, $k_{2}$, $\\ell_{1}$ and $\\ell_{2}$."
    )
    return prompt, w


def solve_symbolic(w):
    import sympy as sp

    s, k1, k2, l1, l2 = sp.symbols("s k_1 k_2 ell_1 ell_2")
    a = sp.Matrix([[0, 1], [-w, 0]])
    b = sp.Matrix([0, 1])
    c = sp.Matrix([[1, 0]])
    k = sp.Matrix([[k1, k2]])
    lg = sp.Matrix([l1, l2])
    # States (x, xhat): x' = A x - B K xhat; xhat' = L C x + (A - B K - L C) xhat.
    big = sp.Matrix(sp.BlockMatrix([[a, -b * k], [lg * c, a - b * k - lg * c]]))
    return sp.expand((s * sp.eye(4) - big).det())


def solve_numeric(w):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, k1, k2, l1, l2 = sp.symbols("s k_1 k_2 ell_1 ell_2")
    expr = sp.expand((s**2 + k2 * s + w + k1) * (s**2 + l1 * s + w + l2))
    for kv1, kv2, lv1, lv2 in ((2.0, 3.0, 5.0, 7.0), (-1.0, 0.5, 2.5, -0.3)):
        a = np.array([[0.0, 1.0], [-w, 0.0]])
        b = np.array([[0.0], [1.0]])
        c = np.array([[1.0, 0.0]])
        k = np.array([[kv1, kv2]])
        lg = np.array([[lv1], [lv2]])
        big = np.block([[a, -b @ k], [lg @ c, a - b @ k - lg @ c]])
        coeffs = np.poly(np.linalg.eigvals(big)).real
        got = sp.Poly(expr.subs({k1: kv1, k2: kv2, l1: lv1, l2: lv2}), s).all_coeffs()
        assert numbers_match(float(np.max(np.abs(np.array(got, float) - coeffs))), 0.0,
                             rtol=0, atol=1e-8)
    return expr
