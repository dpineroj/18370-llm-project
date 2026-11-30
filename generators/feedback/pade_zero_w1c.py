"""Right-half-plane zero of a first-order Pade approximation.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Time delay approximation",
    "family": "pade-first-order-zero-w1c",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "first-order Pade": "e^{-s tau} ~ (1 - s tau/2)/(1 + s tau/2)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A delay $e^{-0.4s}$ is replaced by its first-order Pade approximation "
        r"$\dfrac{1-s\tau/2}{1+s\tau/2}$ with $\tau=0.4$. Give the location of the zero of "
        r"this approximation exactly.",
        0.4,
    )


def solve_symbolic(tau):
    import sympy as sp

    s = sp.Symbol("s")
    return sp.solve(1 - s * sp.nsimplify(tau) / 2, s)[0]


def solve_numeric(tau):
    import numpy as np

    from verify._lib.answer import numbers_match

    zero = np.roots([-tau / 2, 1])[0].real
    assert numbers_match(abs((1 - zero * tau / 2) / (1 + zero * tau / 2)), 0.0, atol=1e-12, rtol=0)
    return zero
