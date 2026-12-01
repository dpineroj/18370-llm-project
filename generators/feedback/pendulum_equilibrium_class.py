"""Stability class of a pendulum equilibrium (hanging or inverted, damped or undamped).

Conventions: config/conventions.md.

theta'' + b theta' + g sin theta = 0. At theta = pi the linearization has a positive eigenvalue:
unstable. At theta = 0 with b > 0: asymptotically stable. At theta = 0 with b = 0 the energy
E = theta'^2/2 + g(1 - cos theta) is conserved: stable but not asymptotically stable.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Nonlinear pendulum equilibria",
    "family": "pendulum-equilibrium-class",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
    "choices": ("asymptotically stable", "stable but not asymptotically stable", "unstable"),
}
CONVENTIONS = {"Lyapunov sense": "Lyapunov sense"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    up = seed % 3 == 0
    b = 0 if (seed % 3 == 2) else rng.choice([0.5, 1, 2])
    if up:
        b = rng.choice([0, 0.5, 1])
    g = rng.choice([4, 9, 10])
    damp = "" if b == 0 else f"+{b:g}\\dot\\theta"
    where = "$\\theta=\\pi$ (pendulum pointing up)" if up else "$\\theta=0$ (pendulum hanging down)"
    prompt = (
        f"Classify, in the Lyapunov sense, the equilibrium {where} with $\\dot\\theta=0$ of the "
        f"pendulum $\\ddot\\theta{damp}+{g}\\sin\\theta=0$. Answer with exactly one of: "
        "asymptotically stable, stable but not asymptotically stable, unstable."
    )
    return prompt, (up, b, g)


def solve_symbolic(params):
    import sympy as sp

    up, b, g = params
    th, om = sp.symbols("theta omega", real=True)
    bb = sp.nsimplify(b)
    f = sp.Matrix([om, -bb * om - g * sp.sin(th)])
    jac = f.jacobian([th, om]).subs({th: sp.pi if up else 0, om: 0})
    ev = list(jac.eigenvals())
    if any(sp.re(e) > 0 for e in ev):
        return "unstable"
    if all(sp.re(e) < 0 for e in ev):
        return "asymptotically stable"
    # Undamped hanging case: the energy is a conserved, positive definite Lyapunov function.
    energy = om**2 / 2 + g * (1 - sp.cos(th))
    vdot = sp.simplify(sp.diff(energy, th) * f[0] + sp.diff(energy, om) * f[1])
    assert vdot == 0
    return "stable but not asymptotically stable"


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    up, b, g = params
    eq = np.pi if up else 0.0

    def rhs(_t, x):
        return [x[1], -b * x[1] - g * np.sin(x[0])]

    sol = solve_ivp(rhs, (0, 60), [eq + 1e-3, 0.0], rtol=1e-10, atol=1e-13, dense_output=True)
    dev = np.abs(sol.y[0] - eq)
    assert numbers_match(float(np.isfinite(dev).all()), 1.0, rtol=0, atol=0)
    if dev.max() > 0.5:
        return "unstable"
    if dev[-1] < 1e-6 and abs(sol.y[1, -1]) < 1e-6:
        return "asymptotically stable"
    return "stable but not asymptotically stable"
