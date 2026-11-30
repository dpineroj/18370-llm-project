"""Sum of a discrete impulse response equals the DC gain.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Discrete DC gain",
    "family": "impulse-response-sum-w1c",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {
    "impulse response": "output for a unit sample at k = 0",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A stable discrete system has $H(z)=\dfrac{z+1}{z^2-0.5z}$. Give the exact sum "
        r"$\sum_{k=0}^{\infty}h[k]$ of its impulse response.",
        (1, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    zero, p = (sp.nsimplify(x) for x in params)
    z = sp.Symbol("z")
    return ((z + zero) / (z**2 - p * z)).subs(z, 1)


def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    zero, p = params
    _, h = signal.dimpulse(([1, zero], [1, -p, 0], 1), n=200)
    total = float(np.sum(np.squeeze(h)))
    assert numbers_match(float(np.squeeze(h)[-1]), 0.0, atol=1e-12, rtol=0)
    return round(total, 10)
