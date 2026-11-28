"""Closed-loop transfer with an inner positive-feedback loop, context before and after.

Conventions: config/conventions.md. Q3 style S (sandwich: unneeded context, data, context, ask).
"""

META = {
    "target_section": "q3",
    "topic": "Block diagram reduction",
    "family": "inner-positive-loop-sandwich",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "positive feedback": "the inner loop adds the fed-back signal",
    "single reduced fraction": "numerator and denominator with no common factor",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A chemical dosing skid has two metering pumps, a stainless mixing "
        r"chamber and a flow meter calibrated to $0.5\%$; the plant operators "
        r"log the dosing rate every minute. None of this enters the model below. "
        r"In normalized units with zero initial conditions the block diagram is: "
        r"$V=G_1(s)\,(R-2Y)$ with $G_1(s)=\dfrac{2}{s+1}$, and an inner loop with "
        r"positive feedback $Y=G_2(s)\,(V+Y)$ with $G_2(s)=\dfrac{1}{s+3}$. "
        r"An earlier layout used negative feedback in the inner loop, giving "
        r"$Y=G_2(s)\,(V-Y)$, but it was rewired last month; the outer sensor gain "
        r"of $2$ was kept. For the current wiring described above, give "
        r"$Y(s)/R(s)$ as a single reduced fraction in $s$.",
        (2, 1, 1, 3, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    g1, a1, g2, a2, h = params
    s, y = sp.symbols("s y")
    v = g1 / (s + a1) * (1 - h * y)
    return sp.factor(sp.solve(sp.Eq(y, g2 / (s + a2) * (v + y)), y)[0])


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    g1, a1, g2, a2, h = params
    # States: v (output of G1), y (output of G2).
    # v' = -a1 v + g1 (r - h y); y' = -a2 y + g2 (v + y).
    am = np.array([[-a1, -g1 * h], [g2, -a2 + g2]], dtype=float)
    bm = np.array([[g1], [0.0]])
    cm = np.array([[0.0, 1.0]])
    num, den = ss2tf(am, bm, cm, [[0.0]])
    assert all(numbers_match(c, round(c), atol=1e-9, rtol=0) for c in [*num[0], *den])
    s = sp.Symbol("s")
    return sp.factor(
        sp.Poly([round(c) for c in num[0]], s).as_expr()
        / sp.Poly([round(c) for c in den], s).as_expr()
    )
