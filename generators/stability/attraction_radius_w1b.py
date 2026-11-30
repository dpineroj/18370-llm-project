"""Radius of the region of attraction of a scalar nonlinear system.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Region of attraction",
    "family": "scalar-attraction-radius-w1b",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"tends to zero": "x(t) -> 0 as t -> infinity"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"The scalar system $\dot x=-x+x^3$ has the equilibrium $x=0$. Find the largest "
        r"$r>0$ such that every initial condition with $|x(0)|<r$ gives a solution that "
        r"tends to zero. Give $r$ exactly.",
        1,
    )


def solve_symbolic(c):
    import sympy as sp

    x = sp.Symbol("x", positive=True)
    return min(sp.solve(-x + c * x**3, x))


def solve_numeric(c):
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    edge = brentq(lambda x: -x + c * x**3, 0.5, 3, xtol=1e-15)
    inside = solve_ivp(lambda t, x: -x + c * x**3, (0, 20), [0.99 * edge], rtol=1e-10)
    assert numbers_match(inside.y[0][-1], 0.0, atol=1e-6, rtol=0)
    return edge
