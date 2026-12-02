"""Linearized state coefficient of xdot = -x^n + u at the equilibrium set by u0, symbolic.

Conventions: config/conventions.md.

Equilibrium x0 = u0^{1/n}; a = d/dx(-x^n) at x0 = -n u0^{(n-1)/n}: n = 2 -> -2 sqrt(u0),
n = 3 -> -3 u0^{2/3}.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Linearization about an input-dependent equilibrium",
    "family": "power-law-linearization-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"u_{0}>0": "u_{0}>0"}


def render(seed):
    assert isinstance(seed, int)
    n = Random(seed).choice([2, 3])
    prompt = (
        f"The scalar system $\\dot x=-x^{{{n}}}+u$ is held at the equilibrium produced by the "
        "constant input $u_{0}>0$, with $x_{0}>0$. Give the coefficient $a$ of the linearized "
        "model $\\delta\\dot x=a\\,\\delta x+\\delta u$ as an expression in $u_{0}$."
    )
    return prompt, n


def solve_symbolic(n):
    import sympy as sp

    x, u0 = sp.symbols("x u_0", positive=True)
    x0 = [r for r in sp.solve(sp.Eq(-(x**n) + u0, 0), x) if r.is_positive][0]
    return sp.simplify(sp.diff(-(x**n), x).subs(x, x0))


def solve_numeric(n):
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    u0 = sp.Symbol("u_0", positive=True)
    expr = -n * u0 ** sp.Rational(n - 1, n)
    for uv in (0.3, 4.0):
        x0 = brentq(lambda x, uv=uv: -(x**n) + uv, 0.0, 10.0)
        h = 1e-6
        slope = (-((x0 + h) ** n) + (x0 - h) ** n) / (2 * h)
        assert numbers_match(slope, float(expr.subs(u0, uv)), rtol=1e-8, atol=0)
    return sp.simplify(expr)
