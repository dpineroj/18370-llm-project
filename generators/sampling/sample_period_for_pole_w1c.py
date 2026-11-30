"""Sampling period that maps a pole to a given radius.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Pole mapping under sampling",
    "family": "sample-period-for-radius-w1c",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "sampling period": "z = exp(s T)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A continuous closed-loop pole at $s=-2$ is sampled with period $T$, so it maps to "
        r"$z=e^{sT}$. Choose the sampling period so the discrete pole is $e^{-0.2}$. Give $T$ "
        r"in seconds exactly.",
        (2, 0.2),
    )


def solve_symbolic(params):
    import sympy as sp

    a, r = params
    t = sp.Symbol("t", positive=True)
    return sp.solve(sp.Eq(sp.exp(-a * t), sp.exp(-sp.nsimplify(r))), t)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, r = params
    t = brentq(lambda x: np.exp(-a * x) - np.exp(-r), 1e-6, 10, xtol=1e-15)
    assert numbers_match(np.log(np.exp(-a * t)), -r, atol=1e-12, rtol=0)
    return round(t, 12)
