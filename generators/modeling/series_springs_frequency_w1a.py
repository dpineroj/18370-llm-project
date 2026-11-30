"""Natural frequency of a mass on two springs in series.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Mechanical modeling",
    "family": "series-springs-frequency-w1a",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"in series": "the springs are connected end to end"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A $0.5$ kg mass slides without friction and is attached to a wall through two "
        r"springs in series with stiffnesses $6$ N/m and $3$ N/m. Give the natural frequency "
        r"of free oscillation in rad/s exactly.",
        (0.5, 6, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    m, k1, k2 = (sp.nsimplify(x) for x in params)
    return sp.sqrt((k1 * k2 / (k1 + k2)) / m)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    m, k1, k2 = params
    # Massless junction between the springs: k1 x1 = k2 (x - x1).
    x1 = k2 / (k1 + k2)
    keq = k1 * x1
    w = np.sqrt(keq / m)
    assert numbers_match(k1 * x1, k2 * (1 - x1), atol=1e-12, rtol=0)
    return float(w)
