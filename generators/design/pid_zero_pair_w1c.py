"""Zeros of an ideal PID controller.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "PID controller zeros",
    "family": "pid-zero-pair-w1c",
    "axis_a": "A8",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {
    "ideal PID": "C(s) = Kp + Ki/s + Kd s",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An ideal PID controller $C(s)=K_p+K_i/s+K_d s$ has $K_p=5$, $K_i=6$ and $K_d=1$. "
        r"Give the set of its finite zeros in increasing order.",
        (5, 6, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    kp, ki, kd = params
    s = sp.Symbol("s")
    return sp.FiniteSet(*sp.solve(kd * s**2 + kp * s + ki, s))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    kp, ki, kd = params
    roots = sorted(np.roots([kd, kp, ki]).real)
    assert all(numbers_match(r, round(r), atol=1e-9, rtol=0) for r in roots)
    return sp.FiniteSet(*[sp.Integer(round(r)) for r in roots])
