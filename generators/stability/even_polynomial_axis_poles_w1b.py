"""Asymptotic stability of an even characteristic polynomial.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Stability classification",
    "family": "even-polynomial-axis-poles-w1b",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"asymptotically stable": "all roots in the open left half-plane"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An undamped closed loop has characteristic polynomial $s^4+5s^2+4$. True or "
        r"false: the closed loop is asymptotically stable. Answer true or false.",
        (5, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    b, c = params
    s = sp.Symbol("s")
    return all(sp.re(r) < 0 for r in sp.roots(s**4 + b * s**2 + c, s))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    b, c = params
    roots = np.roots([1, 0, b, 0, c])
    assert numbers_match(max(abs(roots.real)), 0.0, atol=1e-9, rtol=0)
    return bool(max(roots.real) < -1e-9)
