"""Transfer from an input disturbance to the output under PI control.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Disturbance transfer function",
    "family": "input-disturbance-pi-transfer-w1a",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "plant input": "disturbance adds to the controller output",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $P(s)=\dfrac{1}{s+2}$ is controlled by $C(s)=\dfrac{4}{s}$ in unity "
        r"negative feedback, and a disturbance $d$ adds at the plant input. With the "
        r"reference at zero, give $Y(s)/D(s)$ as a single reduced fraction in $s$.",
        (2, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    a, k = params
    s = sp.Symbol("s")
    p, c = 1 / (s + a), k / s
    return sp.factor(sp.cancel(p / (1 + p * c)))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    a, k = params
    # States: controller integrator z' = -y; plant y' = -a y + k z + d.
    am = np.array([[0.0, -1.0], [k, -a]])
    from scipy.signal import ss2tf

    num, den = ss2tf(am, [[0.0], [1.0]], [[0.0, 1.0]], [[0.0]])
    assert all(numbers_match(x, round(x), atol=1e-9, rtol=0) for x in [*num[0], *den])
    s = sp.Symbol("s")
    return sp.factor(
        sp.Poly([round(x) for x in num[0]], s).as_expr()
        / sp.Poly([round(x) for x in den], s).as_expr()
    )
