"""Transfer function of a third-order ODE with input derivative, symbolic in its coefficients.

Conventions: config/conventions.md.

y''' + a y'' + b y' = c u' -+ d u with zero initial conditions gives
Y/U = (c s -+ d)/(s (s^2 + a s + b)).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Transfer functions from differential equations",
    "family": "ode-to-tf-symbolic",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"initial conditions": "initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    minus = Random(seed).randrange(2) == 1
    rhs = "c\\dot u-du" if minus else "c\\dot u+du"
    prompt = (
        f"A system obeys $\\dddot y+a\\ddot y+b\\dot y={rhs}$, with all initial conditions zero. "
        "Give its transfer function $Y(s)/U(s)$ as a simplified rational expression in $s$, $a$, "
        "$b$, $c$ and $d$."
    )
    return prompt, minus


def solve_symbolic(minus):
    import sympy as sp

    s, a, b, c, d = sp.symbols("s a b c d")
    y, u = sp.symbols("Y U")
    sign = -1 if minus else 1
    eq = sp.Eq(s**3 * y + a * s**2 * y + b * s * y, c * s * u + sign * d * u)
    return sp.factor(sp.solve(eq, y)[0] / u)


def solve_numeric(minus):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    s, a, b, c, d = sp.symbols("s a b c d")
    sign = -1 if minus else 1
    expr = (c * s + sign * d) / (s * (s**2 + a * s + b))
    av, bv, cv, dv, w = 3.0, 2.0, 1.5, 0.5, 1.3
    # Drive the ODE with u = sin(w t), u' = w cos(w t); compare the steady sinusoid with G(jw)
    # (the free integrator adds a constant offset, removed by differencing over one period).

    def rhs(t, x):
        u, du = np.sin(w * t), w * np.cos(w * t)
        return [x[1], x[2], -av * x[2] - bv * x[1] + cv * du + sign * dv * u]

    per = 2 * np.pi / w
    tt = np.linspace(60 * per, 61 * per, 4001)
    sol = solve_ivp(rhs, (0, tt[-1]), [0, 0, 0], t_eval=tt, rtol=1e-11, atol=1e-12)
    yv = sol.y[0] - sol.y[0].mean()
    g = complex(expr.subs({s: 1j * w, a: av, b: bv, c: cv, d: dv}))
    pred = abs(g) * np.sin(w * tt + np.angle(g))
    pred = pred - pred.mean()
    assert numbers_match(float(np.max(np.abs(yv - pred))), 0.0, rtol=0, atol=1e-6)
    return sp.factor(expr)
