"""Classify a transfer function as minimum phase or not.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Minimum-phase systems",
    "family": "minimum-phase-classification-w1a",
    "axis_a": "A2",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"minimum phase": "all poles and zeros in the open left half-plane"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Call a stable rational transfer function minimum phase when all its poles and zeros "
        r"lie in the open left half-plane. True or false: $G(s)=\dfrac{s-2}{(s+1)(s+3)}$ is "
        r"minimum phase because both of its poles are in the open left half-plane. Answer "
        r"true or false.",
        (2, 1, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p1, p2 = params
    s = sp.Symbol("s")
    zeros = sp.solve(s - z, s)
    return all(sp.re(x) < 0 for x in zeros)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    z, p1, p2 = params
    zero = np.roots([1, -z])[0]
    assert numbers_match(abs(zero), z, atol=1e-12, rtol=0)
    return bool(zero.real < 0)
