"""Supremum stabilizing gain of a fifth-order loop whose Routh array loses a whole row.

Conventions: config/conventions.md (unity negative feedback; stability means every root of
the closed-loop characteristic polynomial has negative real part).

At K = K* a pair of closed-loop roots reaches +-j w* (w* > 0), so the s^1 row of the Routh
array vanishes identically and the table is completed with the derivative of the s^2-row
auxiliary polynomial.

Anti-shortcut guards applied in render(seed):
- the open loop is stable, the closed loop is stable on all of (0, K*) and unstable just
  above K* (checked exactly on rational sample points between all critical gains);
- K* is irrational (a root of an irreducible factor of degree >= 2 of the Hurwitz minor),
  so no small integer or single coefficient ratio gives it, and it differs by more than
  5 percent from every ratio of two characteristic-polynomial coefficients at K = 0;
- exactly one root pair sits on the imaginary axis at K*, with w* > 0;
- the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Routh-Hurwitz with a vanishing row",
    "family": "routh-zero-row-quintic-gain",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "every closed-loop pole has negative real part": (
        "every closed-loop pole has negative real part"
    ),
    "4 significant figures": "4 significant figures",
}

ANSWER = "gain"
DEGREE = 5


def _dec(x):
    return format(float(Fraction(x)), "g")


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def _sample(rng):
    poles = tuple(sorted(rng.sample(["0.5", "1", "1.5", "2", "3", "4", "5"], DEGREE - 2),
                         key=Fraction))
    pair = (rng.choice(["0.4", "0.6", "0.8", "1", "1.2", "2"]), rng.choice(["2", "4", "5", "9"]))
    zero = rng.choice([None, "1", "2", "3", "6"])
    if zero in poles:
        return None
    return poles, pair, zero


def _char(params):
    import sympy as sp

    poles, (b1, b0), zero = params
    s, k = sp.symbols("s K")
    q = sp.Rational
    den = sp.prod([s + q(p) for p in poles]) * (s**2 + q(b1) * s + q(b0))
    num = 1 if zero is None else s + q(zero)
    return sp.Poly(sp.expand(den + k * num), s).all_coeffs(), s, k


def _hurwitz(coeffs):
    import sympy as sp

    n = len(coeffs) - 1

    def a(i):
        return coeffs[i] if 0 <= i <= n else 0

    h = sp.Matrix(n, n, lambda i, j: a(2 * j - i + 1))
    return [sp.expand(h[:m, :m].det()) for m in range(1, n + 1)]


def _stable(coeffs, value):
    import sympy as sp

    k = sp.Symbol("K")
    c = [sp.Rational(x.subs(k, value)) if hasattr(x, "subs") else sp.Rational(x) for x in coeffs]
    if any(x <= 0 for x in c):
        return False
    return all(m > 0 for m in _hurwitz(c))


def _critical(params):
    """Exact K* (sympy algebraic number) or None if the seed is not admissible."""
    import sympy as sp

    coeffs, s, k = _char(params)
    minors = _hurwitz(coeffs)
    crit = set()
    for expr in [*coeffs, *minors]:
        poly = sp.Poly(expr, k)
        if poly.degree() > 0:
            crit |= {r for r in sp.real_roots(poly) if r > 0}
    crit = sorted(crit, key=lambda r: sp.N(r, 30))
    if not crit or not _stable(coeffs, sp.Rational(1, 10**6)):
        return None
    edges = [sp.Integer(0), *crit]
    for lo, hi in zip(edges, edges[1:], strict=False):
        mid = sp.Rational(str(sp.N((lo + hi) / 2, 20)))
        if not _stable(coeffs, mid):
            return None if lo == 0 else lo
    return None


def _admissible(params):
    import sympy as sp

    screened = _float_screen(params)
    if screened is None:
        return None
    kfloat, w = screened
    # Exact stage: K* from the Routh-Hurwitz conditions must be irrational, a root of the
    # Hurwitz minor Delta_{n-1}, and equal the floating screen value.
    kstar = _critical(params)
    if kstar is None or kstar.is_Rational:
        return None
    coeffs, s, k = _char(params)
    minimal = sp.Poly(sp.minimal_polynomial(kstar, k), k)
    if not sp.Poly(_hurwitz(coeffs)[-2], k).rem(minimal).is_zero:
        return None
    if abs(float(sp.N(kstar, 30)) / kfloat - 1) > 1e-9:
        return None
    return w, kfloat


def _float_screen(params):
    """Cheap floating-point version of every guard; None if any guard fails."""
    import math

    import numpy as np
    from scipy.optimize import brentq

    poles, (b1, b0), zero = params
    den = np.polymul(np.poly([-float(Fraction(p)) for p in poles]),
                     [1.0, float(Fraction(b1)), float(Fraction(b0))])
    num = np.array([1.0] if zero is None else [1.0, float(Fraction(zero))])

    def abscissa(kk):
        return float(np.max(np.roots(np.polyadd(den, kk * num)).real))

    grid = np.geomspace(1e-3, 5e3, 120)
    hits = [i for i, kk in enumerate(grid) if abscissa(kk) > 0]
    if not hits or hits[0] == 0 or not 10 * float(Fraction(b0)) < grid[hits[0]]:
        return None
    i = hits[0]
    kf = brentq(abscissa, grid[i - 1], grid[i], xtol=1e-14, rtol=1e-15)
    base = np.polyadd(den, 0 * num)
    ratios = [abs(x / y) for x in base for y in base if y != 0 and x != 0]
    if any(abs(kf / r - 1) < 0.05 for r in ratios):
        return None
    roots = np.roots(np.polyadd(den, kf * num))
    axis = [r for r in roots if abs(r.real) < 1e-7]
    if len(axis) != 2 or min(abs(r.imag) for r in axis) < 0.05:
        return None
    if any(r.real > -0.02 for r in roots if abs(r.real) >= 1e-7):
        return None
    w = max(r.imag for r in axis)
    if ANSWER == "frequency":
        marks = [math.sqrt(float(Fraction(b0))), *(float(Fraction(p)) for p in poles),
                 float(Fraction(zero))]
        if any(abs(w / x - 1) < 0.05 for x in marks) or not _rounding_safe(w):
            return None
    elif not _rounding_safe(kf):
        return None
    return kf, w


def _factored(params):
    poles, (b1, b0), zero = params
    num = "K" if zero is None else f"K(s+{_dec(zero)})"
    lin = _dec(b1) if b1 != "1" else ""
    den = "".join(f"(s+{_dec(p)})" for p in poles) + f"(s^{{2}}+{lin}s+{_dec(b0)})"
    return num, den


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        params = _sample(rng)
        if params and _admissible(params):
            break
    num, den = _factored(params)
    prompt = (
        "A proportional gain $K>0$ closes a unity negative feedback loop around a plant, "
        "giving the loop transfer function\n"
        "$$\n"
        f"L(s)=\\dfrac{{{num}}}{{{den}}}\n"
        "$$\n"
        "The closed loop is called stable when every closed-loop pole has negative real part; "
        "it is stable for all sufficiently small $K>0$. Find the supremum $K^{*}$ of the "
        "gains such that the closed loop is stable for every $K$ with $0<K<K^{*}$. Give "
        "$K^{*}$ as a single number to 4 significant figures."
    )
    return prompt, params


def solve_symbolic(params):
    # Exact: smallest positive gain at which the Hurwitz minor Delta_{n-1}(K) changes the
    # stability verdict, located among the real roots of every Routh-Hurwitz condition.
    return _critical(params)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    poles, (b1, b0), zero = params
    den = np.polymul(np.poly([-float(Fraction(p)) for p in poles]),
                     [1.0, float(Fraction(b1)), float(Fraction(b0))])
    num = np.array([1.0] if zero is None else [1.0, float(Fraction(zero))])

    def abscissa(kk):
        return float(np.max(np.roots(np.polyadd(den, kk * num)).real))

    # Independent route: first sign change of the spectral abscissa on a gain sweep.
    grid = np.geomspace(1e-4, 1e5, 4001)
    vals = [abscissa(kk) for kk in grid]
    i = next(j for j, v in enumerate(vals) if v > 0)
    kstar = brentq(abscissa, grid[i - 1], grid[i], xtol=1e-14, rtol=1e-15)
    roots = np.roots(np.polyadd(den, kstar * num))
    pair = sorted(roots, key=lambda r: abs(r.real))[:2]
    assert numbers_match(pair[0].real, 0.0, rtol=0, atol=1e-6)
    return kstar
