"""Steady drive force for a car holding speed on a grade.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Vehicle modeling",
    "family": "cruise-grade-steady-force-w1a",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"steady": "constant speed, zero acceleration"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A car of mass $1000$ kg obeys $m\dot v=F-50v-mg\sin\theta$ with $g=9.8$ m/s$^2$ and "
        r"a road grade with $\sin\theta=0.02$. Give the exact steady drive force $F$ in N "
        r"that holds a steady speed of $20$ m/s.",
        (1000, 50, 9.8, 0.02, 20),
    )


def solve_symbolic(params):
    import sympy as sp

    m, b, g, sn, v = (sp.nsimplify(x) for x in params)
    return b * v + m * g * sn


def solve_numeric(params):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    m, b, g, sn, v = params
    force = brentq(lambda f: f - b * v - m * g * sn, 0, 1e5, xtol=1e-12)
    assert numbers_match((force - b * v - m * g * sn) / m, 0.0, atol=1e-12, rtol=0)
    return round(force, 9)
