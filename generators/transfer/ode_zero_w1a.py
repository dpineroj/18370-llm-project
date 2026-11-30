"""Zero of a transfer function read from a differential equation.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Transfer function from an ODE",
    "family": "ode-input-derivative-zero-w1a",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"zero initial conditions": "transfer function of the zero-state response"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system with zero initial conditions obeys $\ddot y+3\dot y+2y=\dot u+4u$. Its "
        r"transfer function $Y(s)/U(s)$ has one finite zero. Give it exactly.",
        (4,),
    )


def solve_symbolic(params):
    import sympy as sp

    (z,) = params
    s = sp.Symbol("s")
    return sp.solve(s + z, s)[0]


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    (z,) = params
    roots = np.roots([1, z])
    assert numbers_match(np.polyval([1, z], roots[0]), 0.0, atol=1e-12, rtol=0)
    return float(roots[0].real)
