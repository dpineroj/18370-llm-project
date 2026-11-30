"""Closed-loop characteristic polynomial with sensor dynamics.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Feedback with sensor dynamics",
    "family": "sensor-dynamics-characteristic-w1a",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"negative feedback": "the sensor output is subtracted from the reference"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A forward path $G(s)=\dfrac{10}{s(s+2)}$ is closed by negative feedback through a "
        r"sensor $H(s)=\dfrac{1}{s+5}$. Give the closed-loop characteristic polynomial as a "
        r"monic polynomial in $s$.",
        (10, 2, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, b = params
    s = sp.Symbol("s")
    return sp.expand(s * (s + a) * (s + b) + k)


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    k, a, b = params
    poly = np.polyadd(np.poly([0, -a, -b]), [0, 0, 0, k])
    assert all(numbers_match(x, round(x), atol=1e-12, rtol=0) for x in poly)
    s = sp.Symbol("s")
    return sp.Poly([round(x) for x in poly], s).as_expr()
