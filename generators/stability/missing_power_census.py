"""Root location census of a sixth-order characteristic polynomial with Routh special cases.

Conventions: config/conventions.md. Pilot style L (long exact computation).
"""

META = {
    "target_section": "q3",
    "topic": "Routh-Hurwitz root location count",
    "family": "routh-special-case-census",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "multiplicity": "repeated roots counted with multiplicity",
    "ordered triple": "answer format (a, b, c)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A closed-loop system has characteristic polynomial "
        "$p(s)=s^6+4s^4+5s^3-6s^2+20s-24$. Counting multiplicity, report the ordered "
        "triple $(a,b,c)$ where $a$ is the number of roots with positive real part, "
        "$b$ the number on the imaginary axis, and $c$ the number with negative real "
        "part. Give three integers.",
        (1, 0, 4, 5, -6, 20, -24),
    )


def solve_symbolic(coeffs):
    import sympy as sp

    s = sp.Symbol("s")
    poly = sp.Poly(coeffs, s)
    counts = [0, 0, 0]
    for factor, mult in sp.factor_list(poly.as_expr())[1]:
        for root in sp.Poly(factor, s).all_roots():
            re = sp.re(root)
            counts[0 if re > 0 else 1 if re == 0 else 2] += mult
    return sp.Tuple(*counts)


def solve_numeric(coeffs):
    import numpy as np

    from verify._lib.answer import numbers_match

    roots = np.roots(coeffs)
    tol = 1e-7
    counts = (
        int(sum(r.real > tol for r in roots)),
        int(sum(abs(r.real) <= tol for r in roots)),
        int(sum(r.real < -tol for r in roots)),
    )
    assert numbers_match(sum(counts), len(coeffs) - 1, atol=0, rtol=0)
    return counts
