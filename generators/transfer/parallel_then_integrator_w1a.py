"""Reduction of a parallel pair in series with an integrator.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Block diagram reduction",
    "family": "parallel-pair-series-integrator-w1a",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"single reduced fraction": "numerator and denominator with no common factor"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Blocks $G_1=\dfrac{1}{s+1}$ and $G_2=\dfrac{2}{s+3}$ are connected in parallel "
        r"(their outputs add), and the sum drives $G_3=\dfrac{1}{s}$ in series. Give the "
        r"overall transfer function as a single reduced fraction in $s$.",
        ((1, 1), (2, 3)),
    )


def solve_symbolic(params):
    import sympy as sp

    (k1, p1), (k2, p2) = params
    s = sp.Symbol("s")
    return sp.factor(sp.cancel((k1 / (s + p1) + k2 / (s + p2)) / s))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    (k1, p1), (k2, p2) = params
    num = np.polyadd(np.polymul([k1], [1, p2]), np.polymul([k2], [1, p1]))
    den = np.polymul(np.polymul([1, p1], [1, p2]), [1, 0])
    assert all(numbers_match(x, round(x), atol=1e-12, rtol=0) for x in [*num, *den])
    s = sp.Symbol("s")
    return sp.factor(
        sp.Poly([round(x) for x in num], s).as_expr()
        / sp.Poly([round(x) for x in den], s).as_expr()
    )
