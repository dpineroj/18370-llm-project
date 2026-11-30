"""Discrete Lyapunov equation for a scalar stable system.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Discrete Lyapunov equation",
    "family": "discrete-lyapunov-scalar-w1b",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {"discrete Lyapunov equation": "a P a - P = -1"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A scalar sampled system obeys $x[k+1]=\frac{1}{2}x[k]$. Its quadratic "
        r"Lyapunov function $V=Px^2$ satisfies the discrete Lyapunov equation "
        r"$aPa-P=-1$ with $a=\frac{1}{2}$. Give the exact value of $P$.",
        (1, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    num, den = params
    a = sp.Rational(num, den)
    p = sp.Symbol("p")
    return sp.solve(sp.Eq(a * p * a - p, -1), p)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import solve_discrete_lyapunov

    from verify._lib.answer import numbers_match

    num, den = params
    a = np.array([[num / den]])
    p = solve_discrete_lyapunov(a.T, np.eye(1))
    assert numbers_match(float(a[0, 0] ** 2 * p[0, 0] - p[0, 0]), -1.0, atol=1e-12, rtol=0)
    return float(p[0, 0])
