"""DC gain of a state-space model.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "State-space steady-state gain",
    "family": "state-space-dc-gain-w1a",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"DC gain": "steady output per unit constant input"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A stable system has $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(-1,0)$ and "
        r"$(1,-2)$, $B=(1,0)^T$ and $C=(0,1)$. Give its DC gain exactly.",
        ((-1, 0, 1, -2), (1, 0), (0, 1)),
    )


def solve_symbolic(params):
    import sympy as sp

    (a11, a12, a21, a22), b, c = params
    a = sp.Matrix([[a11, a12], [a21, a22]])
    return (-sp.Matrix([c]) * a.inv() * sp.Matrix(b))[0]


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    (a11, a12, a21, a22), b, c = params

    def rhs(t, x):
        return [a11 * x[0] + a12 * x[1] + b[0], a21 * x[0] + a22 * x[1] + b[1]]

    sol = solve_ivp(rhs, (0, 60), [0.0, 0.0], rtol=1e-12, atol=1e-12)
    y = c[0] * sol.y[0][-1] + c[1] * sol.y[1][-1]
    assert numbers_match(rhs(0, sol.y[:, -1])[0], 0.0, atol=1e-9, rtol=0)
    return round(y, 9)
