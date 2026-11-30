"""Sample of a discrete first-order step response.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Discrete step response",
    "family": "discrete-step-third-sample-w1c",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unit step": "u[k] = 1 for k >= 0",
    "zero initial conditions": "y[k] = 0 for k < 1",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A discrete system $H(z)=\dfrac{0.5}{z-0.5}$ with zero initial conditions is driven "
        r"by a unit step applied at $k=0$. Give the output $y[3]$ exactly.",
        (0.5, 0.5, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    g, p, k = (sp.nsimplify(x) for x in params)
    y = sp.Integer(0)
    vals = []
    for _ in range(int(k) + 1):
        vals.append(y)
        y = p * y + g  # y[k+1] = p y[k] + g u[k], u = 1
    return vals[int(k)]


def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    g, p, k = params
    _, y = signal.dstep(([g], [1, -p], 1), n=k + 1)
    val = float(np.squeeze(y)[k])
    assert numbers_match(float(np.squeeze(y)[0]), 0.0, atol=1e-12, rtol=0)
    return val
