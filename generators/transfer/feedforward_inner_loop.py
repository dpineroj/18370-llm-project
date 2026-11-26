"""Reduced reference-to-output transfer of a loop with an inner loop and feedforward.

Conventions: config/conventions.md. Pilot style L (long exact computation).
"""

META = {
    "target_section": "q3",
    "topic": "Block diagram reduction",
    "family": "feedforward-inner-loop-reduction",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "single reduced fraction": "numerator and denominator with no common factor",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "In a block diagram with zero initial conditions, the outer error is "
        "$E=R-Y$. A controller $G_1(s)=\\dfrac{1}{s+2}$ acts on $E$, and its output "
        "is added to a feedforward signal $\\frac{1}{2} R$ to form $V$. The signal $V$ "
        "drives an inner loop: $W=V-2Y$ and $Y=G_2(s)W$ with "
        "$G_2(s)=\\dfrac{3}{s+1}$. Give $Y(s)/R(s)$ as a single reduced fraction "
        "in $s$.",
        (2, 1, 3, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, g, h = params
    s, y = sp.symbols("s y")
    v = (1 - y) / (s + a) + sp.Rational(1, 2)
    return sp.factor(sp.solve(sp.Eq(y, g / (s + b) * (v - h * y)), y)[0])


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    a, b, g, h = params
    # Independent route: state-space realisation, then the transfer at many points,
    # then exact polynomial recovery from integer-scaled coefficients.
    # States: xc (controller), y (plant). xc' = -a xc + (r - y); y' = -b y + g (xc + r/2 - h y).
    am = np.array([[-a, -1.0], [g, -b - g * h]])
    bm = np.array([[1.0], [g / 2]])
    cm = np.array([[0.0, 1.0]])
    num, den = __import__("scipy").signal.ss2tf(am, bm, cm, [[0.0]])
    num, den = 2 * num[0], 2 * den
    assert all(numbers_match(c, round(c), atol=1e-9, rtol=0) for c in [*num, *den])
    s = sp.Symbol("s")
    return sp.factor(
        sp.Poly([round(c) for c in num], s).as_expr()
        / sp.Poly([round(c) for c in den], s).as_expr()
    )
