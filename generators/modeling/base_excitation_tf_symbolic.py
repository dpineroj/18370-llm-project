"""Base-excited mass-spring-damper: absolute or relative displacement over base motion.

Conventions: config/conventions.md.

m x'' = -c (x' - y') - k (x - y): X/Y = (c s + k)/(m s^2 + c s + k).
Relative z = x - y: Z/Y = -m s^2/(m s^2 + c s + k).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Base excitation",
    "family": "base-excitation-tf-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"gravity balanced": "gravity balanced"}


def render(seed):
    assert isinstance(seed, int)
    rel = Random(seed).randrange(2) == 1
    ask = ("the relative displacement $z(t)=x(t)-y(t)$, give $Z(s)/Y(s)$" if rel
           else "$x(t)$ as the output, give $X(s)/Y(s)$")
    prompt = (
        "A mass $m$ is supported by a spring $k$ and a damper $c$ in parallel, whose lower ends "
        "are attached to a base that moves vertically with displacement $y(t)$. Let $x(t)$ be "
        "the displacement of the mass, both measured from the static equilibrium (gravity "
        f"balanced). Taking {ask} as a simplified expression in $s$, $m$, $c$ and $k$."
    )
    return prompt, rel


def solve_symbolic(rel):
    import sympy as sp

    s, m, c, k = sp.symbols("s m c k", positive=True)
    x, y = sp.symbols("X Y")
    sol = sp.solve(sp.Eq(m * s**2 * x, -c * s * (x - y) - k * (x - y)), x)[0]
    out = (sol - y) if rel else sol
    return sp.factor(sp.simplify(out / y))


def solve_numeric(rel):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    s, m, c, k = sp.symbols("s m c k", positive=True)
    den = m * s**2 + c * s + k
    expr = -m * s**2 / den if rel else (c * s + k) / den
    mv, cv, kv, w = 2.0, 0.8, 5.0, 1.3

    def rhs(t, z):
        y, yd = np.sin(w * t), w * np.cos(w * t)
        return [z[1], (-cv * (z[1] - yd) - kv * (z[0] - y)) / mv]

    per = 2 * np.pi / w
    tt = np.linspace(80 * per, 81 * per, 2001)
    sol = solve_ivp(rhs, (0, tt[-1]), [0.0, 0.0], t_eval=tt, rtol=1e-11, atol=1e-12)
    out = sol.y[0] - (np.sin(w * tt) if rel else 0)
    g = complex(expr.subs({s: 1j * w, m: mv, c: cv, k: kv}))
    pred = abs(g) * np.sin(w * tt + np.angle(g))
    assert numbers_match(float(np.max(np.abs(out - pred))), 0.0, rtol=0, atol=1e-6)
    return sp.factor(expr)
