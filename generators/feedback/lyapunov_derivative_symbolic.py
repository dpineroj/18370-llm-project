"""Time derivative of a quadratic Lyapunov candidate along a nonlinear system, symbolic.

Conventions: config/conventions.md.

V = x1^2 + x2^2 for x1' = -x1 + x2, x2' = -x1 - x2^3: Vdot = -2 x1^2 - 2 x2^4.
Variant x1' = -x1^3 + x2, x2' = -x1 - x2: Vdot = -2 x1^4 - 2 x2^2.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Lyapunov function derivatives",
    "family": "lyapunov-derivative-symbolic",
    "axis_a": "A10",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"along trajectories": "along trajectories"}


def render(seed):
    assert isinstance(seed, int)
    swap = Random(seed).randrange(2) == 1
    sysx = ("$\\dot x_{1}=-x_{1}^{3}+x_{2}$, $\\dot x_{2}=-x_{1}-x_{2}$" if swap
            else "$\\dot x_{1}=-x_{1}+x_{2}$, $\\dot x_{2}=-x_{1}-x_{2}^{3}$")
    prompt = (
        f"For the system {sysx} and the function $V=x_{{1}}^{{2}}+x_{{2}}^{{2}}$, give the time "
        "derivative $\\dot V$ along trajectories as a simplified expression in $x_{1}$ and "
        "$x_{2}$."
    )
    return prompt, swap


def _field(swap, x1, x2):
    if swap:
        return (-(x1**3) + x2, -x1 - x2)
    return (-x1 + x2, -x1 - x2**3)


def solve_symbolic(swap):
    import sympy as sp

    x1, x2 = sp.symbols("x_1 x_2", real=True)
    v = x1**2 + x2**2
    f1, f2 = _field(swap, x1, x2)
    return sp.expand(sp.diff(v, x1) * f1 + sp.diff(v, x2) * f2)


def solve_numeric(swap):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    x1, x2 = sp.symbols("x_1 x_2", real=True)
    expr = -2 * x1**4 - 2 * x2**2 if swap else -2 * x1**2 - 2 * x2**4
    f = sp.lambdify((x1, x2), expr, "numpy")
    for z0 in ((0.7, -0.4), (-1.2, 0.9)):
        sol = solve_ivp(lambda _t, z: list(_field(swap, z[0], z[1])), (0, 1e-3), list(z0),
                        rtol=1e-12, atol=1e-14)
        v0 = z0[0] ** 2 + z0[1] ** 2
        v1 = sol.y[0, -1] ** 2 + sol.y[1, -1] ** 2
        assert numbers_match((v1 - v0) / 1e-3, float(f(*z0)), rtol=1e-2, atol=0)
    assert np.isfinite(float(f(1.0, 1.0)))
    return sp.expand(expr)
