"""Classify an equilibrium of a damped double-well (Duffing-type) oscillator by linearization.

Conventions: config/conventions.md.

x'' + c x' + x^3 - x = 0. At x = +-1 the stiffness is 3x^2 - 1 = 2 > 0 with c > 0: asymptotically
stable. At x = 0 the stiffness is -1: saddle, unstable.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Equilibria of a double-well oscillator",
    "family": "duffing-equilibrium-class",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
    "choices": ("asymptotically stable", "stable but not asymptotically stable", "unstable"),
}
CONVENTIONS = {"by linearization": "by linearization"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    x0 = rng.choice([1, -1, 0])
    c = rng.choice(["0.5", "1", "2"])
    damp = "\\dot x" if c == "1" else f"{c}\\dot x"
    prompt = (
        f"Classify the equilibrium $x={x0}$, $\\dot x=0$ of $\\ddot x+{damp}+x^{{3}}-x=0$ by "
        "linearization. Answer with exactly one of: asymptotically stable, stable but not "
        "asymptotically stable, unstable."
    )
    return prompt, (x0, c)


def solve_symbolic(params):
    import sympy as sp

    x0, c = params
    x, v = sp.symbols("x v", real=True)
    f = sp.Matrix([v, -sp.Rational(c) * v - x**3 + x])
    jac = f.jacobian([x, v]).subs({x: x0, v: 0})
    ev = list(jac.eigenvals())
    if any(sp.re(e) > 0 for e in ev):
        return "unstable"
    if all(sp.re(e) < 0 for e in ev):
        return "asymptotically stable"
    return "stable but not asymptotically stable"


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    x0, c = params
    cv = float(c)

    def rhs(_t, z):
        return [z[1], -cv * z[1] - z[0] ** 3 + z[0]]

    devs = []
    for dz in ((1e-3, 0.0), (-1e-3, 0.0), (0.0, 1e-3)):
        sol = solve_ivp(rhs, (0, 80), [x0 + dz[0], dz[1]], rtol=1e-11, atol=1e-13)
        devs.append(np.max(np.abs(sol.y[0] - x0)))
        end = abs(sol.y[0, -1] - x0) + abs(sol.y[1, -1])
        devs.append(end)
    assert numbers_match(float(np.isfinite(devs).all()), 1.0, rtol=0, atol=0)
    if max(devs) > 0.1:
        return "unstable"
    if max(devs[1::2]) < 1e-8:
        return "asymptotically stable"
    return "stable but not asymptotically stable"
