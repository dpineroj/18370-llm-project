"""Unit-step response of a repeated real pole, symbolic in t and a.

Conventions: config/conventions.md.

1/(s+a)^2: y = (1 - e^{-a t} - a t e^{-a t})/a^2. a^2/(s+a)^2: y = 1 - e^{-a t} - a t e^{-a t}.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Step response with a repeated pole",
    "family": "repeated-pole-step-symbolic",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unit-step response": "unit-step response"}


def render(seed):
    assert isinstance(seed, int)
    unit = Random(seed).randrange(2) == 1
    g = "\\dfrac{a^{2}}{(s+a)^{2}}" if unit else "\\dfrac{1}{(s+a)^{2}}"
    prompt = (
        f"Give the unit-step response $y(t)$, $t\\geq0$, of $G(s)={g}$ with $a>0$ (initially at "
        "rest) as an expression in $t$ and $a$."
    )
    return prompt, unit


def solve_symbolic(unit):
    import sympy as sp

    s, t, a = sp.symbols("s t a", positive=True)
    g = a**2 / (s + a) ** 2 if unit else 1 / (s + a) ** 2
    y = sp.inverse_laplace_transform(sp.apart(g / s, s), s, t).subs(sp.Heaviside(t), 1)
    return sp.simplify(y)


def solve_numeric(unit):
    import numpy as np
    import sympy as sp
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    t, a = sp.symbols("t a", positive=True)
    base = 1 - sp.exp(-a * t) - a * t * sp.exp(-a * t)
    expr = base if unit else base / a**2
    for av in (0.5, 3.0):
        tt = np.linspace(0, 20 / av, 4001)
        _, y = step(([av**2 if unit else 1.0], [1.0, 2 * av, av**2]), T=tt)
        f = sp.lambdify(t, expr.subs(a, av), "numpy")
        assert numbers_match(float(np.max(np.abs(y - f(tt)))), 0.0, rtol=0, atol=1e-8)
    return sp.simplify(expr)
