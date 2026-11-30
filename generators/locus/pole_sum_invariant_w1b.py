"""Sum of closed-loop poles along a root locus.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus pole sum",
    "family": "closed-loop-pole-sum-w1b",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "1 + L(s) = 0"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A unity negative feedback loop has $L(s)=\dfrac{K}{s(s+2)(s+5)}$. With "
        r"$K=10$, give the exact sum of the three closed-loop poles.",
        (2, 5, 10),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, k = params
    s = sp.Symbol("s")
    coeffs = sp.Poly(sp.expand(s * (s + a) * (s + b) + k), s).all_coeffs()
    return -coeffs[1] / coeffs[0]


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, b, k = params
    roots = np.roots(np.polyadd(np.poly([0, -a, -b]), [0, 0, 0, k]))
    total = float(np.sum(roots).real)
    assert numbers_match(np.sum(roots).imag, 0.0, atol=1e-9, rtol=0)
    return round(total, 9)
