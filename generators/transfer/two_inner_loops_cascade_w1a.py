"""Cascade of two blocks each wrapped in its own feedback loop.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Block diagram reduction",
    "family": "two-inner-loops-cascade-w1a",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"negative feedback": "each loop subtracts its feedback signal"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Block $G_1=\dfrac{1}{s+1}$ has its own negative feedback loop with gain $H_1=2$, "
        r"and block $G_2=\dfrac{1}{s}$ has its own negative feedback loop with gain $H_2=3$. "
        r"The two closed inner loops are connected in cascade with no outer loop. Give the "
        r"overall transfer function as a single reduced fraction in $s$.",
        ((1, 2), (0, 3)),
    )


def solve_symbolic(params):
    import sympy as sp

    (p1, h1), (p2, h2) = params
    s = sp.Symbol("s")
    g1, g2 = 1 / (s + p1), 1 / (s + p2)
    return sp.factor(sp.cancel(g1 / (1 + g1 * h1) * g2 / (1 + g2 * h2)))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    (p1, h1), (p2, h2) = params
    den = np.polymul([1, p1 + h1], [1, p2 + h2])
    assert all(numbers_match(x, round(x), atol=1e-12, rtol=0) for x in den)
    s = sp.Symbol("s")
    return sp.factor(1 / sp.Poly([round(x) for x in den], s).as_expr())
