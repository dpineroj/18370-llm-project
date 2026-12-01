"""Number of disjoint gain intervals giving closed-loop stability (conditionally stable locus).

Conventions: config/conventions.md (unity negative feedback with gain K > 0; stability means
every closed-loop pole has negative real part).

The stable set {K > 0 : D(s) + K N(s) is Hurwitz} is a finite union of disjoint open intervals.
Root-locus branches cross the imaginary axis several times, so the set has at least two pieces.

Anti-shortcut guards applied in render(seed):
- at least two stable intervals, and no critical gain with stability on both sides (so every
  interval boundary is a genuine change);
- consecutive critical gains differ by a factor of at least 1.05 and lie in [1e-3, 1e4], so
  a dense gain sweep resolves every interval;
- the open loop is not stable for all K > 0 nor unstable for all K > 0.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Conditionally stable root locus",
    "family": "conditional-stability-interval-count",
    "axis_a": "A5",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "every closed-loop pole has negative real part": (
        "every closed-loop pole has negative real part"
    ),
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _sample(rng):
    integrators = rng.choice([0, 1, 2])
    real_poles = tuple(rng.sample(["-1", "0.5", "1", "2", "5", "10"], rng.choice([1, 2])))
    pair = rng.choice([None, ("0.2", "4"), ("0.4", "9"), ("1", "1")])
    zeros = tuple(rng.sample(["0.5", "1", "2", "3", "4"], rng.choice([1, 2])))
    zpair = rng.choice([None, ("1", "2"), ("2", "5")])
    return integrators, real_poles, pair, zeros, zpair


def _polys(params):
    """Exact (D, N) coefficient lists with Fractions; poles at -p for listed p (p may be < 0)."""
    integrators, real_poles, pair, zeros, zpair = params
    q = Fraction

    def mul(a, b):
        out = [q(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] += x * y
        return out

    den = [q(1)]
    for _ in range(integrators):
        den = mul(den, [q(1), q(0)])
    for p in real_poles:
        den = mul(den, [q(1), q(p)])
    if pair:
        den = mul(den, [q(1), q(pair[0]), q(pair[1])])
    num = [q(1)]
    for z in zeros:
        num = mul(num, [q(1), q(z)])
    if zpair:
        num = mul(num, [q(1), q(zpair[0]), q(zpair[1])])
    return den, num


def _char(den, num, k):
    num = [Fraction(0)] * (len(den) - len(num)) + list(num)
    return [a + k * b for a, b in zip(den, num, strict=True)]


def _hurwitz_stable(coeffs):
    """Exact Routh test (strict); None if a first-column zero makes the test inconclusive."""
    if any(c <= 0 for c in coeffs):
        return False
    rows = [list(coeffs[0::2]), list(coeffs[1::2])]
    width = len(rows[0])
    rows = [r + [Fraction(0)] * (width - len(r)) for r in rows]
    while len(rows) < len(coeffs):
        a, b = rows[-2], rows[-1]
        if b[0] == 0:
            return False
        rows.append([(b[0] * a[i + 1] - a[0] * b[i + 1]) / b[0] for i in range(width - 1)]
                    + [Fraction(0)])
    return all(r[0] > 0 for r in rows)


def _sweep(params, grid):
    import numpy as np

    den, num = _polys(params)
    d = np.array([float(c) for c in den])
    n = np.array([float(c) for c in num])
    return np.array([np.max(np.roots(np.polyadd(d, k * n)).real) < 0 for k in grid])


def _runs(mask):
    return int(mask[0]) + int(sum(1 for a, b in zip(mask, mask[1:], strict=False) if b and not a))


def _critical(params):
    """Exact positive critical gains (sympy algebraic numbers), sorted."""
    import sympy as sp

    den, num = _polys(params)
    k = sp.Symbol("K")
    coeffs = [sp.Rational(c.numerator, c.denominator) for c in _char(den, num, 0)]
    numc = [0] * (len(den) - len(num)) + [sp.Rational(c.numerator, c.denominator) for c in num]
    poly = [sp.expand(a + k * b) for a, b in zip(coeffs, numc, strict=True)]
    nn = len(poly) - 1

    def a(i):
        return poly[i] if 0 <= i <= nn else 0

    h = sp.Matrix(nn, nn, lambda i, j: a(2 * j - i + 1))
    conditions = [*poly, *(sp.expand(h[:m, :m].det()) for m in range(1, nn + 1))]
    crit = set()
    for expr in conditions:
        pk = sp.Poly(expr, k)
        if pk.degree() > 0:
            crit |= {r for r in sp.real_roots(pk) if r > 0}
    return sorted(crit, key=lambda r: float(sp.N(r, 30)))


def _exact_intervals(params):
    import sympy as sp

    den, num = _polys(params)
    crit = _critical(params)
    vals = [float(sp.N(c, 30)) for c in crit]
    if not vals:
        return None
    probes = [vals[0] / 2] + [(x + y) / 2 for x, y in zip(vals, vals[1:], strict=False)]
    probes.append(2 * vals[-1] + 1)
    stable = [_hurwitz_stable(_char(den, num, Fraction(str(round(p, 12))))) for p in probes]
    # A critical gain with stability on both sides would split one interval at a point.
    if any(x and y for x, y in zip(stable, stable[1:], strict=False)):
        return None
    return _runs(stable), vals


def _admissible(params):
    import numpy as np

    den, num = _polys(params)
    if len(num) >= len(den):
        return None
    grid = np.geomspace(1e-3, 1e4, 4001)
    mask = _sweep(params, grid)
    if _runs(mask) < 2:
        return None
    got = _exact_intervals(params)
    if got is None or got[0] < 2:
        return None
    count, vals = got
    if vals[0] < 1e-3 or vals[-1] > 1e4:
        return None
    if any(y / x < 1.05 for x, y in zip(vals, vals[1:], strict=False)):
        return None
    return count


def _factored(params):
    integrators, real_poles, pair, zeros, zpair = params

    def lin(p):
        p = Fraction(p)
        return f"(s+{_dec(p)})" if p > 0 else f"(s-{_dec(-p)})"

    num = "K" + "".join(lin(z) for z in zeros)
    if zpair:
        num += f"(s^{{2}}+{_dec(zpair[0]) if Fraction(zpair[0]) != 1 else ''}s+{_dec(zpair[1])})"
    den = {0: "", 1: "s", 2: "s^{2}"}[integrators] + "".join(lin(p) for p in real_poles)
    if pair:
        den += f"(s^{{2}}+{_dec(pair[0]) if Fraction(pair[0]) != 1 else ''}s+{_dec(pair[1])})"
    return num, den


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        params = _sample(rng)
        if _admissible(params):
            break
    num, den = _factored(params)
    prompt = (
        "A gain $K>0$ closes a unity negative feedback loop with loop transfer function\n"
        "$$\n"
        f"L(s)=\\dfrac{{{num}}}{{{den}}}\n"
        "$$\n"
        "The closed loop is called stable when every closed-loop pole has negative real part. "
        "The set of gains $K>0$ for which the closed loop is stable is a union of disjoint "
        "open intervals of the positive real axis. How many such intervals are there? Give the "
        "number of intervals as a single integer."
    )
    return prompt, params


def solve_symbolic(params):
    import sympy as sp

    got = _exact_intervals(params)
    assert got is not None
    return sp.Integer(got[0])


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    # Independent route: dense geometric gain sweep of the closed-loop spectral abscissa.
    grid = np.geomspace(1e-5, 1e6, 15001)
    count = _runs(_sweep(params, grid))
    # A second, offset grid must resolve the same number of intervals.
    shifted = _runs(_sweep(params, grid * 10 ** (0.5 * np.log10(grid[1] / grid[0]))))
    assert numbers_match(float(count), float(shifted), rtol=0, atol=0)
    return count
