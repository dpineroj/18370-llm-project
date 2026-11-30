"""Number of equilibria of a cubic nonlinear system.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Nonlinear equilibria",
    "family": "cubic-equilibrium-count-w1c",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {
    "equilibria": "real solutions of f(x) = 0",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An unforced nonlinear system obeys $\dot x=x-x^3$. How many equilibria does it have "
        r"on the real line? Give one integer.",
        (1, -1),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b = params
    x = sp.Symbol("x", real=True)
    return sp.Integer(len(sp.solve(a * x + b * x**3, x)))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, b = params
    roots = np.roots([b, 0, a, 0])
    real = [r for r in roots if abs(r.imag) < 1e-12]
    assert numbers_match(
        sum(abs(np.polyval([b, 0, a, 0], r.real)) for r in real), 0.0, atol=1e-9, rtol=0
    )
    return len(real)
