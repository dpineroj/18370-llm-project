"""Minimum-phase transfer function from its magnitude squared.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Transfer function from magnitude response",
    "family": "min-phase-from-magnitude-w1b",
    "axis_a": "A6",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {
    "minimum phase": "no right-half-plane poles or zeros",
    "positive DC gain": "G(0) > 0",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A stable, minimum phase, rational $G(s)$ with positive DC gain has squared "
        r"magnitude $|G(j\omega)|^2=\dfrac{1}{\omega^2+4}$ for all real $\omega$. Give "
        r"$G(s)$ exactly.",
        4,
    )


def solve_symbolic(c):
    import sympy as sp

    s = sp.Symbol("s")
    pole = [r for r in sp.solve(s**2 - c, s) if r < 0][0]
    return 1 / (s - pole)


def solve_numeric(c):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    # Spectral factor: the left-half-plane root of -s^2 + c.
    root = min(np.roots([-1, 0, c]).real)
    assert numbers_match(abs(1 / (1j * 1.0 - root)) ** 2, 1 / (1 + c), atol=1e-12, rtol=0)
    s = sp.Symbol("s")
    return 1 / (s + int(round(-root)))
