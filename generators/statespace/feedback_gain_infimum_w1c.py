"""Smallest feedback gain that stabilizes an unstable mode.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Stabilization by state feedback",
    "family": "unstable-mode-gain-infimum-w1c",
    "axis_a": "A7",
    "axis_b": "B4",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {
    "state feedback": "u = -k x_1",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system has $\dot x_1=x_1+u$ and $\dot x_2=-x_2$, and uses the state feedback "
        r"$u=-kx_1$ with real $k$. The closed loop is asymptotically stable exactly when $k$ "
        r"exceeds a threshold. Give that threshold exactly.",
        (1, -1),
    )


def solve_symbolic(params):
    import sympy as sp

    a1, a2 = params
    k = sp.Symbol("k")
    assert a2 < 0
    return sp.solve(sp.Eq(a1 - k, 0), k)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a1, a2 = params

    def abscissa(k):
        return max(np.linalg.eigvals(np.array([[a1 - k, 0.0], [0.0, a2]])).real)

    k = brentq(abscissa, -10, 10, xtol=1e-14)
    assert numbers_match(abscissa(k + 0.5), -0.5, atol=1e-9, rtol=0)
    return round(k, 10)
