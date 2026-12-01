"""Observer error characteristic polynomial det(sI - A + LC), symbolic in a, l1 and l2.

Conventions: config/conventions.md.

Oscillator A = [[0,1],[-a,0]], C = [1,0]: s^2 + l1 s + a + l2.
Motor A = [[0,1],[0,-a]], C = [1,0]: s^2 + (a + l1) s + a l1 + l2.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Observer error dynamics",
    "family": "observer-charpoly-symbolic",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"\\det(sI-A+LC)": "\\det(sI-A+LC)"}


def render(seed):
    assert isinstance(seed, int)
    motor = Random(seed).randrange(2) == 1
    eq2 = "\\dot x_{2}=-ax_{2}+u" if motor else "\\dot x_{2}=-ax_{1}+u"
    prompt = (
        f"For the plant $\\dot x_{{1}}=x_{{2}}$, ${eq2}$ (with constant $a$) and measurement "
        "$y=x_{1}$, a full-order observer $\\dot{\\hat x}=A\\hat x+Bu+L(y-C\\hat x)$ uses the gain "
        "$L=(\\ell_{1},\\ell_{2})^{T}$. Give the characteristic polynomial $\\det(sI-A+LC)$ of "
        "the estimation-error dynamics, expanded as a polynomial in $s$ with coefficients in "
        "$a$, $\\ell_{1}$ and $\\ell_{2}$."
    )
    return prompt, motor


def solve_symbolic(motor):
    import sympy as sp

    s, a, l1, l2 = sp.symbols("s a ell_1 ell_2")
    am = sp.Matrix([[0, 1], [0, -a]]) if motor else sp.Matrix([[0, 1], [-a, 0]])
    lm, cm = sp.Matrix([l1, l2]), sp.Matrix([[1, 0]])
    return sp.expand((s * sp.eye(2) - am + lm * cm).det())


def solve_numeric(motor):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, a, l1, l2 = sp.symbols("s a ell_1 ell_2")
    expr = (s**2 + (a + l1) * s + a * l1 + l2) if motor else (s**2 + l1 * s + a + l2)
    for av, p, q in ((2.0, 3.0, -1.0), (-0.5, 0.7, 4.0)):
        am = np.array([[0, 1], [0, -av]]) if motor else np.array([[0, 1], [-av, 0]])
        err = am - np.array([[p], [q]]) @ np.array([[1.0, 0.0]])
        coeffs = np.poly(np.linalg.eigvals(err)).real
        got = sp.Poly(expr.subs({a: av, l1: p, l2: q}), s).all_coeffs()
        assert numbers_match(float(np.max(np.abs(np.array(got, float) - coeffs))), 0.0,
                             rtol=0, atol=1e-10)
    return sp.expand(expr)
