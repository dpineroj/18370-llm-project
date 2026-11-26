"""Bilinear image of zeros at infinity. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Bilinear image of zeros at infinity",
    "family": "warped-numerator",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"monic denominator": "Normalize the leading denominator coefficient to one."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"Discretize $G(s)={n * n}/(s+{n})^2$ by the bilinear substitution "
        f"$s={n}(z-1)/(z+1)$, with no further gain scaling. Write the reduced result "
        f"as a ratio of polynomials in $z$ with monic denominator. Give only the "
        f"exact numerator as a polynomial in $z$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    z = sp.Symbol("z")
    s = n * (z - 1) / (z + 1)
    num, den = sp.fraction(sp.cancel(n**2 / (s + n) ** 2))
    return sp.expand(num / sp.LC(sp.Poly(den, z)))


def solve_numeric(n):
    from fractions import Fraction

    import sympy as sp
    from scipy.signal import bilinear

    from verify._lib.answer import numbers_match

    z = sp.Symbol("z")
    b, a = bilinear([n * n], [1, 2 * n, n * n], fs=n / 2)
    assert numbers_match(a[0], 1, rtol=0, atol=1e-12)
    return sum(
        sp.Rational(Fraction(float(v)).limit_denominator(100)) * z ** (2 - i)
        for i, v in enumerate(b)
    )
