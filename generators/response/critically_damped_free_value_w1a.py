"""Free response of a critically damped system at a stated time.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Free response",
    "family": "critically-damped-free-response-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"unforced": "zero input, response to the initial conditions only"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An unforced system obeys $\ddot y+4\dot y+4y=0$ with $y(0)=1$ and $\dot y(0)=0$, "
        r"time in seconds. Give the exact value of $y(1)$.",
        (4, 4, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    b, c, when = params
    t = sp.Symbol("t")
    y = sp.Function("y")
    sol = sp.dsolve(
        y(t).diff(t, 2) + b * y(t).diff(t) + c * y(t),
        y(t),
        ics={y(0): 1, y(t).diff(t).subs(t, 0): 0},
    )
    return sp.simplify(sol.rhs.subs(t, when))


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    b, c, when = params
    a = np.array([[0.0, 1.0], [-c, -b]])
    x = expm(a * when) @ np.array([1.0, 0.0])
    assert numbers_match(np.trace(a), -b, atol=0, rtol=0)
    return float(x[0])
