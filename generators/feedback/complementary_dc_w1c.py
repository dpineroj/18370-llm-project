"""DC complementary sensitivity from a DC loop gain.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Sensitivity functions",
    "family": "complementary-sensitivity-dc-w1c",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "complementary sensitivity": "T = L/(1+L)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A unity negative feedback loop has DC loop gain $L(0)=4$. Give the DC value of the "
        r"complementary sensitivity $T=L/(1+L)$ exactly.",
        4,
    )


def solve_symbolic(l0):
    import sympy as sp

    return sp.Rational(l0, 1 + l0)


def solve_numeric(l0):
    from verify._lib.answer import numbers_match

    s_val = 1 / (1 + l0)
    t_val = 1 - s_val
    assert numbers_match(t_val, l0 * s_val, atol=1e-12, rtol=0)
    return t_val
