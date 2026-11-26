"""Limits of the linearization stability test. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Limits of the linearization stability test",
    "family": "indirect-failure",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"strictly negative real part": "The sufficient linearization test is strict."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized positioning actuator obeys $\\dot x=u$ and nonlinear "
        f"feedback applies $u=-{n}x^3$. True or false: the Jacobian at the "
        "origin satisfies the sufficient test for local exponential stability "
        "that every eigenvalue have strictly negative real part. Answer true or "
        "false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    x = sp.Symbol("x")
    return bool(sp.diff(-n * x**3, x).subs(x, 0) < 0)


def solve_numeric(n):
    from functools import partial

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    def slope(h):
        return ((-n * h**3) - (-n * (-h) ** 3)) / (2 * h)

    # Richardson extrapolation is exact for this cubic.
    value = (4 * slope(0.5) - slope(1)) / 3
    assert close(value, 0)
    return bool(value < 0)
