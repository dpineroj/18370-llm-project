"""Coefficient range for a stable discrete quadratic.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Jury stability test",
    "family": "jury-middle-coefficient-bound-w1c",
    "axis_a": "A9",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "strictly inside the unit circle": "Schur stability",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A discrete closed loop has characteristic polynomial $z^2+az+0.5$ with real $a$. "
        r"Both roots lie strictly inside the unit circle exactly when $|a|$ is below a bound. "
        r"Give that bound exactly.",
        0.5,
    )


def solve_symbolic(c0):
    import sympy as sp

    c = sp.nsimplify(c0)
    assert abs(c) < 1
    return 1 + c  # P(1) > 0 and P(-1) > 0 give |a| < 1 + c0


def solve_numeric(c0):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def radius(a):
        return max(abs(np.roots([1, a, c0]))) - 1

    bound = brentq(radius, 0.0, 3.0, xtol=1e-14)
    assert numbers_match(radius(-bound), 0.0, atol=1e-9, rtol=0)
    return round(bound, 10)
