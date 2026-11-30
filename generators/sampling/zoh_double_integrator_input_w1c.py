"""Input matrix of a ZOH-discretized double integrator.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Exact discretization",
    "family": "zoh-double-integrator-input-w1c",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "zero-order hold": "piecewise-constant input",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A cart obeys $\ddot x=u$ with state $(x,\dot x)$. It is discretized with a "
        r"zero-order hold and period $T=0.2$ s, giving $x[k+1]=A_dx[k]+B_du[k]$. Give the "
        r"first entry of $B_d$ exactly.",
        0.2,
    )


def solve_symbolic(period):
    import sympy as sp

    t, tau = sp.nsimplify(period), sp.Symbol("tau")
    a = sp.Matrix([[0, 1], [0, 0]])
    return sp.integrate((a * tau).exp() * sp.Matrix([0, 1]), (tau, 0, t))[0]


def solve_numeric(period):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    m = expm(np.array([[0, 1, 0], [0, 0, 1], [0, 0, 0]], float) * period)
    bd = m[:2, 2]
    assert numbers_match(bd[1], period, atol=1e-12, rtol=0)
    return round(float(bd[0]), 12)
