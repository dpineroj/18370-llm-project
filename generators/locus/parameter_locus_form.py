"""Put a parameter-dependent characteristic polynomial in root-locus form 1 + a L(s) = 0.

Conventions: config/conventions.md.

p0(s) + a p1(s) = 0  <=>  1 + a p1(s)/p0(s) = 0, so L = p1/p0.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root locus in a non-gain parameter",
    "family": "parameter-locus-form",
    "axis_a": "A5",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"root-locus": "root-locus"}

# (displayed polynomial, p0 coefficients, p1 coefficients), highest power first.
CASES = [
    ("s^{3}+(5+a)s^{2}+(6+a)s+2a", (1, 5, 6, 0), (1, 1, 2)),
    ("s^{3}+4s^{2}+(3+a)s+2a", (1, 4, 3, 0), (1, 2)),
    ("s^{2}+(2+a)s+5+3a", (1, 2, 5), (1, 3)),
    ("s^{3}+(3+a)s^{2}+(2+a)s+a", (1, 3, 2, 0), (1, 1, 1)),
]
# The same polynomials written independently for the symbolic solver.
PYTHON = [
    "s**3+(5+a)*s**2+(6+a)*s+2*a",
    "s**3+4*s**2+(3+a)*s+2*a",
    "s**2+(2+a)*s+5+3*a",
    "s**3+(3+a)*s**2+(2+a)*s+a",
]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    prompt = (
        f"The closed-loop characteristic polynomial of a system is ${CASES[k][0]}$, where "
        "$a\\geq0$ is a design parameter. Rewrite the characteristic equation in the form "
        "$1+aL(s)=0$, with $L$ independent of $a$, so that root-locus rules apply to $a$. "
        "Give $L(s)$ in lowest terms as an expression in $s$."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    s, a = sp.symbols("s a")
    poly = sp.expand(sp.sympify(PYTHON[k], locals={"s": s, "a": a}))
    p0 = poly.subs(a, 0)
    p1 = sp.expand(sp.diff(poly, a))
    assert sp.expand(p0 + a * p1 - poly) == 0
    # No common factor, so 1 + a p1/p0 = 0 keeps every closed-loop root.
    assert sp.degree(sp.gcd(p0, p1), s) == 0
    return sp.factor(p1 / p0)


def solve_numeric(k):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    s = sp.Symbol("s")
    _, p0, p1 = CASES[k]
    lval = sp.Poly(list(p1), s).as_expr() / sp.Poly(list(p0), s).as_expr()
    num, den = sp.fraction(sp.cancel(lval))
    nc = [float(c) for c in sp.Poly(num, s).all_coeffs()]
    dc = [float(c) for c in sp.Poly(den, s).all_coeffs()]
    for av in (0.5, 2.0, 7.0):
        direct = np.sort_complex(np.roots(np.polyadd(p0, av * np.array(p1, dtype=float))))
        via_l = np.sort_complex(np.roots(np.polyadd(dc, av * np.array(nc))))
        for x, y in zip(direct, via_l, strict=True):
            assert numbers_match(abs(x - y), 0.0, rtol=0, atol=1e-8)
    return sp.factor(lval)
