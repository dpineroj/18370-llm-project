"""Total response (initial condition plus step input) of a scalar system, symbolic in t.

Conventions: config/conventions.md.

xdot = -a x + b u, x(0) = x0, u = 1: y = b/a + (x0 - b/a) e^{-a t}.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Zero-input plus zero-state response",
    "family": "ic-plus-step-symbolic",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"initial condition": "initial condition"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, b, x0 = rng.choice([1, 2, 4]), rng.choice([1, 2, 3]), rng.choice([3, -1, 2, 5])
    rhs = f"-{a}x+{b}u" if a != 1 else f"-x+{b}u"
    rhs = rhs.replace("+1u", "+u")
    prompt = (
        f"For $\\dot x={rhs}$, $y=x$, with initial condition $x(0)={x0}$ and a unit step input "
        "$u(t)=1$ for $t\\geq0$, give $y(t)$ for $t\\geq0$ as an expression in $t$."
    )
    return prompt, (a, b, x0)


def solve_symbolic(params):
    import sympy as sp

    a, b, x0 = params
    t = sp.Symbol("t", nonnegative=True)
    x = sp.Function("x")
    sol = sp.dsolve(sp.Eq(x(t).diff(t), -a * x(t) + b), x(t), ics={x(0): x0})
    return sp.expand(sol.rhs)


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a, b, x0 = params
    t = sp.Symbol("t", nonnegative=True)
    expr = sp.Rational(b, a) + (x0 - sp.Rational(b, a)) * sp.exp(-a * t)
    tt = np.linspace(0, 5, 501)
    sol = solve_ivp(lambda _t, x: [-a * x[0] + b], (0, 5), [x0], t_eval=tt, rtol=1e-11,
                    atol=1e-13)
    f = sp.lambdify(t, expr, "numpy")
    assert numbers_match(float(np.max(np.abs(sol.y[0] - f(tt)))), 0.0, rtol=0, atol=1e-8)
    return sp.expand(expr)
