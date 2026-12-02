"""Laplace transform of a free response from initial conditions, symbolic in s.

Conventions: config/conventions.md.

y'' + a1 y' + a0 y = 0: s^2 Y - s y0 - v0 + a1 (s Y - y0) + a0 Y = 0, so
Y = (y0 s + v0 + a1 y0)/(s^2 + a1 s + a0).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Initial conditions in the Laplace domain",
    "family": "ic-laplace-symbolic",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"Laplace transform": "Laplace transform"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a1, a0 = rng.choice([(3, 2), (4, 3), (2, 5), (5, 6)])
    y0, v0 = rng.choice([1, 2, -1]), rng.choice([0, 1, -2, 3])
    prompt = (
        f"The system $\\ddot y+{a1}\\dot y+{a0}y=0$ starts from $y(0)={y0}$, "
        f"$\\dot y(0)={v0}$. Give its Laplace transform $Y(s)$ as a simplified rational "
        "expression in $s$."
    )
    return prompt, (a1, a0, y0, v0)


def solve_symbolic(params):
    import sympy as sp

    a1, a0, y0, v0 = params
    s, big_y = sp.symbols("s Y")
    eq = sp.Eq(s**2 * big_y - s * y0 - v0 + a1 * (s * big_y - y0) + a0 * big_y, 0)
    return sp.factor(sp.solve(eq, big_y)[0])


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a1, a0, y0, v0 = params
    s = sp.Symbol("s")
    sp_pos, t = sp.symbols("s_pos t", positive=True)
    expr = (y0 * s + v0 + a1 * y0) / (s**2 + a1 * s + a0)
    yt = sp.inverse_laplace_transform(expr.subs(s, sp_pos), sp_pos, t)
    f = sp.lambdify(t, yt, "numpy")
    tt = np.linspace(0.01, 5, 300)
    sol = solve_ivp(lambda _t, z: [z[1], -a1 * z[1] - a0 * z[0]], (0, 5), [y0, v0], t_eval=tt,
                    rtol=1e-11, atol=1e-13)
    assert numbers_match(float(np.max(np.abs(sol.y[0] - f(tt)))), 0.0, rtol=0, atol=1e-8)
    return sp.factor(expr)
