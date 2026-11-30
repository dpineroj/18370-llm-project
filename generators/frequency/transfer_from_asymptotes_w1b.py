"""First-order transfer function identified from Bode asymptotes.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Transfer function from Bode plot",
    "family": "first-order-from-asymptotes-w1b",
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
        r"A stable minimum phase first-order system with positive DC gain has an "
        r"asymptotic Bode magnitude plot that is flat at $20$ dB below $2$ rad/s and "
        r"falls at $-20$ dB/decade above $2$ rad/s. Give its transfer function $G(s)$ "
        r"exactly.",
        (20, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    db, corner = params
    s = sp.Symbol("s")
    dc = sp.Integer(10) ** sp.Rational(db, 20)
    return sp.simplify(dc * corner / (s + corner))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    db, corner = params
    dc = 10 ** (db / 20)
    gain = dc * corner
    assert numbers_match(abs(gain / (1j * corner + corner)), dc / np.sqrt(2), atol=1e-9, rtol=0)
    s = sp.Symbol("s")
    return sp.Integer(round(gain)) / (s + corner)
