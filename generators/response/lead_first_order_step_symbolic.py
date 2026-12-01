"""Symbolic unit step response of a first-order system with a zero.

Conventions: config/conventions.md.

G(s) = (b s + 1)/(tau s + 1) with numeric b, tau: y(t) = 1 + (b/tau - 1) e^{-t/tau} for t >= 0,
which jumps to b/tau at t = 0+. Seeds give both b > tau (overshooting jump) and b < tau.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "First-order step response with a zero",
    "family": "first-order-zero-step-symbolic",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"zero initial conditions": "zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        b = Fraction(rng.choice(["0.5", "1", "2", "3", "4", "0.25"]))
        tau = Fraction(rng.choice(["0.5", "1", "2", "4", "5"]))
        if b != tau:
            break
    fb, ft = (format(float(x), "g") for x in (b, tau))
    prompt = (
        f"A system has transfer function $G(s)=\\dfrac{{{fb}s+1}}{{{ft}s+1}}$ with time in "
        "seconds. From zero initial conditions it receives a unit step input at $t=0$. Find its "
        "output $y(t)$ for $t>0$ as an exact expression in $t$."
    )
    return prompt, (str(b), str(tau))


def solve_symbolic(params):
    import sympy as sp

    b, tau = (sp.Rational(x) for x in params)
    s, t = sp.symbols("s t", positive=True)
    y = sp.inverse_laplace_transform((b * s + 1) / ((tau * s + 1) * s), s, t)
    return sp.expand(sp.simplify(y.subs(sp.Heaviside(t), 1)))


def solve_numeric(params):
    import sympy as sp
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    b, tau = (sp.Rational(x) for x in params)
    t = sp.Symbol("t", positive=True)
    # Independent route: partial fractions by hand, checked against SciPy's step response.
    expr = sp.expand(1 + (b / tau - 1) * sp.exp(-t / tau))
    grid = [i / 1000 for i in range(2001)]
    _, yy = step(([float(b), 1.0], [float(tau), 1.0]), T=grid)
    for tv, yv in ((0.1, yy[100]), (0.7, yy[700]), (2.0, yy[2000])):
        assert numbers_match(float(expr.subs(t, tv)), float(yv), rtol=1e-6, atol=1e-9)
    return expr
