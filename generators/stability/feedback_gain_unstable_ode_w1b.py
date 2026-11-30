"""Smallest feedback gain stabilizing an unstable second-order plant.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Stabilization by position feedback",
    "family": "position-feedback-threshold-w1b",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"asymptotically stable": "both roots in the open left half-plane"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An unstable process obeys $\ddot x+2\dot x-3x=u$, and position feedback "
        r"$u=-kx$ is applied. Find the infimum of the gains $k$ for which the closed "
        r"loop is asymptotically stable. Give the exact value.",
        (2, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    damp, spring = params
    k = sp.Symbol("k")
    return sp.solve(sp.Eq(k - spring, 0), k)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    damp, spring = params

    def abscissa(k):
        return max(np.roots([1, damp, k - spring]).real)

    edge = brentq(abscissa, 0, 20, xtol=1e-14)
    assert abscissa(edge + 0.1) < 0 and numbers_match(abscissa(edge), 0.0, atol=1e-7, rtol=0)
    return round(edge, 9)
