"""Inverse z-transform of z/((z - 1)(z - p)) as a closed form in k.

Conventions: config/conventions.md.

X(z) = z/((z-1)(z-p)) = (1/(1-p)) [z/(z-1) - z/(z-p)], so x[k] = (1 - p^k)/(1 - p) for k >= 0.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Inverse z-transform",
    "family": "inverse-ztransform-symbolic",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"k\\geq0": "k\\geq0"}

POLES = ("1/2", "1/3", "-1/2", "1/4", "2/3")


def _fmt(p):
    f = Fraction(p)
    if f.denominator in (2, 4):
        return format(float(f), "g")
    return f"\\frac{{{f.numerator}}}{{{f.denominator}}}"


def render(seed):
    assert isinstance(seed, int)
    p = POLES[Random(seed).randrange(len(POLES))]
    f = Fraction(p)
    sign = "-" if f > 0 else "+"
    mag = _fmt(str(abs(f)))
    prompt = (
        f"Find the sequence $x[k]$, $k\\geq0$, whose z-transform is "
        f"$X(z)=\\dfrac{{z}}{{(z-1)(z{sign}{mag})}}$. Give $x[k]$ as a closed-form expression "
        "in $k$."
    )
    return prompt, p


def solve_symbolic(p):
    import sympy as sp

    z = sp.Symbol("z")
    k = sp.Symbol("k", integer=True, nonnegative=True)
    pv = sp.Rational(p)
    # Partial fractions of X(z)/z = A/(z-1) + B/(z-p) give x[k] = A + B p^k.
    parts = sp.apart(1 / ((z - 1) * (z - pv)), z)
    a = sp.residue(parts, z, 1)
    b = sp.residue(parts, z, pv)
    return sp.simplify(a + b * pv**k)


def solve_numeric(p):
    import numpy as np
    import sympy as sp
    from scipy.signal import lfilter

    from verify._lib.answer import numbers_match

    k = sp.Symbol("k", integer=True, nonnegative=True)
    pv = sp.Rational(p)
    expr = (1 - pv**k) / (1 - pv)
    # X(z) = z^{-1} / ((1 - z^{-1})(1 - p z^{-1})): impulse response by recursion.
    den = np.polymul([1.0, -1.0], [1.0, -float(pv)])
    imp = np.zeros(30)
    imp[0] = 1.0
    seq = lfilter([0.0, 1.0], den, imp)
    for kv in range(30):
        assert numbers_match(seq[kv], float(expr.subs(k, kv)), rtol=1e-12, atol=1e-12)
    return sp.simplify(expr)
