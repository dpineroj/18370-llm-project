"""Time constant recovered from one point of a first-order step response.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "System identification from a step",
    "family": "time-constant-from-step-point-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"first-order": "response y(t) = y_final (1 - exp(-t/tau))"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A first-order system starting at rest receives a step input. Its output settles at "
        r"$8$ and passes through $4$ at $t=2$ s. Assuming the first-order form "
        r"$y(t)=y_\infty(1-e^{-t/\tau})$, give the exact time constant $\tau$ in seconds.",
        (8, 4, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    yf, yp, tp = params
    tau = sp.Symbol("tau", positive=True)
    return sp.solve(sp.Eq(yf * (1 - sp.exp(-tp / tau)), yp), tau)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    yf, yp, tp = params
    tau = brentq(lambda x: yf * (1 - np.exp(-tp / x)) - yp, 0.01, 100, xtol=1e-15)
    assert numbers_match(yf * (1 - np.exp(-tp / tau)), yp, atol=1e-12, rtol=0)
    return tau
