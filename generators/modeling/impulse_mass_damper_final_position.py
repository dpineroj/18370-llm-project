"""Position of a damped free mass after a force impulse, symbolic.

Conventions: config/conventions.md.

m x'' + b x' = I delta(t): v(0+) = I/m, x(t) = (I/b)(1 - e^{-b t/m}). Final position I/b;
position at one time constant t = m/b is (I/b)(1 - e^{-1}).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Impulse response of a damped mass",
    "family": "impulse-mass-damper-position",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"force impulse": "force impulse"}


def render(seed):
    assert isinstance(seed, int)
    final = Random(seed).randrange(2) == 0
    ask = ("its final position $\\lim_{t\\to\\infty}x(t)$" if final
           else "its position at time $t=m/b$")
    prompt = (
        "A mass $m$ moves on a line with viscous damping $b$ (friction force $-b\\dot x$) and "
        "no spring. Initially at rest at $x=0$, it receives a force impulse of strength $I$ "
        f"(units N$\\cdot$s) at $t=0$. Give {ask} as an expression in $m$, $b$ and $I$."
    )
    return prompt, final


def solve_symbolic(final):
    import sympy as sp

    s, t = sp.symbols("s t", positive=True)
    m, b, imp = sp.symbols("m b I", positive=True)
    xs = imp / (m * s**2 + b * s)
    if final:
        return sp.simplify(sp.limit(s * xs, s, 0))
    xt = sp.inverse_laplace_transform(xs, s, t)
    return sp.simplify(xt.subs(t, m / b))


def solve_numeric(final):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    m, b, imp = sp.symbols("m b I", positive=True)
    expr = imp / b if final else imp / b * (1 - sp.exp(-1))
    for mv, bv, iv in ((2.0, 0.5, 3.0), (0.7, 4.0, 1.5)):
        tend = 60 * mv / bv if final else mv / bv
        sol = solve_ivp(lambda _t, z, mv=mv, bv=bv: [z[1], -bv / mv * z[1]], (0, tend),
                        [0.0, iv / mv], rtol=1e-11, atol=1e-13)
        assert numbers_match(float(sol.y[0, -1]), float(expr.subs({m: mv, b: bv, imp: iv})),
                             rtol=1e-8, atol=0)
    assert np.isfinite(float(expr.subs({m: 1, b: 1, imp: 1})))
    return expr
