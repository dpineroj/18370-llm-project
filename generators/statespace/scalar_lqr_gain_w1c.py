"""Optimal LQR gain for a scalar unstable plant.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Linear quadratic regulator",
    "family": "scalar-lqr-gain-w1c",
    "axis_a": "A7",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "quadratic cost": "J = integral of (x^2 + u^2)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A scalar plant $\dot x=x+u$ is regulated by the state feedback $u=-kx$ that "
        r"minimizes the quadratic cost $J=\int_0^\infty (x^2+u^2)\,dt$. Give the optimal gain "
        r"$k$ exactly.",
        (1, 1, 1, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, q, r = params
    p = sp.Symbol("p", positive=True)
    sol = [x for x in sp.solve(2 * a * p - p**2 * b**2 / r + q, p) if x > 0][0]
    return sp.simplify(b * sol / r)


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import solve_continuous_are

    from verify._lib.answer import numbers_match

    a, b, q, r = params
    p = solve_continuous_are(np.array([[a]]), np.array([[b]]), np.array([[q]]), np.array([[r]]))
    k = float(b * p[0, 0] / r)
    assert numbers_match(a - b * k, -np.sqrt(a**2 + q * b**2 / r), atol=1e-9, rtol=0)
    return k
