"""Transfer function of a first-order difference equation.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Difference equations",
    "family": "difference-equation-transfer-w1c",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {
    "zero initial conditions": "transfer function relation",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A digital controller computes $y[k]=0.6\,y[k-1]+0.2\,u[k]+0.4\,u[k-1]$ with zero "
        r"initial conditions. Give its transfer function $Y(z)/U(z)$ as a single ratio of "
        r"polynomials in $z$.",
        (0.6, 0.2, 0.4),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b0, b1 = (sp.nsimplify(x) for x in params)
    z = sp.Symbol("z")
    return sp.cancel((b0 + b1 / z) / (1 - a / z))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy import signal

    from verify._lib.answer import numbers_match

    a, b0, b1 = params
    _, h = signal.dimpulse(([b0, b1], [1, -a], 1), n=6)
    h = np.squeeze(h)
    assert numbers_match(h[2], a * h[1], atol=1e-12, rtol=0)
    z = sp.Symbol("z")
    num = 5 * b0 * z + 5 * b1
    den = 5 * z - 5 * a
    return sp.cancel(sp.nsimplify(num) / sp.nsimplify(den))
