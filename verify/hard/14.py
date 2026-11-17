"""Verify 1.14.hard: N,M coprime in S and N/M in S => 1/M in S (via M^-1 = X(N/M)+Y); false without coprimeness (N=M=(s-1)/(s+1))."""

import pathlib
import sys
from fractions import Fraction

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.14.hard")
s = sp.symbols("s")
rng = np.random.default_rng(1414)


# ---------------------------------------------------------------- exact membership test for S
def routh_hurwitz(poly):
    co = [Fraction(int(v.p), int(v.q)) for v in (sp.Rational(x) for x in sp.Poly(poly, s).all_coeffs())]
    while co and co[0] == 0:
        co.pop(0)
    if not co:
        return False
    if co[0] < 0:
        co = [-v for v in co]
    n = len(co) - 1
    if n == 0:
        return True
    width = n // 2 + 1
    a = co[0::2] + [Fraction(0)] * (width - len(co[0::2]))
    b = co[1::2] + [Fraction(0)] * (width - len(co[1::2]))
    col = [a[0], b[0]]
    for _ in range(2, n + 1):
        if b[0] == 0:
            return False
        new = [(b[0] * a[i + 1] - a[0] * b[i + 1]) / b[0] for i in range(width - 1)] + [Fraction(0)]
        a, b = b, new
        col.append(new[0])
    return all(v > 0 for v in col)


def in_S(expr):
    """expr proper real-rational with all poles in open LHP (exact, after cancellation)."""
    num, den = sp.fraction(sp.cancel(sp.together(expr)))
    if num == 0:
        return True
    pn, pd = sp.Poly(num, s), sp.Poly(den, s)
    return pn.degree() <= pd.degree() and routh_hurwitz(pd.as_expr())


# Routh sanity against numpy roots
bad = 0
for _ in range(200):
    deg = int(rng.integers(1, 6))
    co = [int(v) for v in rng.integers(-3, 10, size=deg + 1)]
    co[0] = co[0] or 1
    r = np.roots(co)
    if np.min(np.abs(r.real)) < 1e-6:
        continue
    if routh_hurwitz(sum(sp.Integer(v) * s ** (deg - i) for i, v in enumerate(co))) != bool(np.all(r.real < 0)):
        bad += 1
c.check("exact S-membership (Routh) agrees with numpy roots", bad == 0, f"mismatches={bad}")

# ---------------------------------------------------------------- 1. the counterexample, exactly
N = M = (s - 1) / (s + 1)
c.check("counterexample: N, M in S", in_S(N) and in_S(M), "")
c.check("counterexample: N M^-1 = 1 in S", sp.simplify(N / M) == 1 and in_S(N / M), "")
Minv = sp.cancel(1 / M)
c.check("counterexample: M^-1=(s+1)/(s-1) NOT in S (exact pole at s=1)",
        (not in_S(Minv)) and sp.solve(sp.fraction(Minv)[1], s) == [1], f"M^-1={Minv}")
c.check("counterexample: N(1)=M(1)=0 so X N + Y M vanishes at s=1 for all X,Y analytic there",
        N.subs(s, 1) == 0 and M.subs(s, 1) == 0, "")
# brute-force: try to solve X N + Y M = 1 with X,Y in S of a generic low-order form -> must be impossible
a0, a1, b0, b1 = sp.symbols("a0 a1 b0 b1")
Xg = (a1 * s + a0) / (s + 2)
Yg = (b1 * s + b0) / (s + 2)
eqs = sp.Poly(sp.numer(sp.together(Xg * N + Yg * M - 1)), s).all_coeffs()
c.check("counterexample: no Bezout solution exists in a generic first-order family (system inconsistent)",
        sp.solve(eqs, [a0, a1, b0, b1], dict=True) == [], f"#eqs={len(eqs)}")

# ---------------------------------------------------------------- 2. explicit coprime instances with constructed Bezout X,Y
def rand_pos():
    return sp.Rational(int(rng.integers(1, 30)), int(rng.integers(1, 6)))


def hurwitz_poly(k):
    p = sp.Integer(1)
    for _ in range(k):
        p *= s + rand_pos()
    return sp.expand(p)


n_ok = 0
n_tried = 0
id_fail = 0
for trial in range(30):
    k = int(rng.integers(1, 4))
    m = hurwitz_poly(k)  # N/M in S forces M's RHP zeros into N; coprime forbids common ones -> m Hurwitz
    deg_n = int(rng.integers(0, k + 1))
    roots_n = []
    for _ in range(deg_n):
        r = sp.Rational(int(rng.integers(-20, 21)), int(rng.integers(1, 4)))
        roots_n.append(r)
    n = sp.expand(sp.Rational(int(rng.integers(1, 9))) * sp.prod([s - r for r in roots_n])) if roots_n else sp.Rational(int(rng.integers(1, 9)))
    if sp.degree(sp.gcd(n, m), s) > 0:
        continue
    f = hurwitz_poly(k)
    g = hurwitz_poly(k - 1) if k >= 2 else sp.Integer(1)
    Nn, Mm = n / f, m / f
    # solve x n + y m = f g, deg x, deg y <= k-1 (Sylvester)
    xs = sp.symbols(f"x0:{k}")
    ys = sp.symbols(f"y0:{k}")
    x = sum(xs[i] * s**i for i in range(k))
    y = sum(ys[i] * s**i for i in range(k))
    sol = sp.solve(sp.Poly(sp.expand(x * n + y * m - f * g), s).all_coeffs(), list(xs) + list(ys), dict=True)
    n_tried += 1
    if not sol:
        continue
    X = x.subs(sol[0]) / g
    Y = y.subs(sol[0]) / g
    X = X.subs({v: 0 for v in xs})
    Y = Y.subs({v: 0 for v in ys})
    bez = sp.simplify(X * Nn + Y * Mm - 1) == 0
    member = in_S(X) and in_S(Y) and in_S(Nn) and in_S(Mm) and in_S(Nn / Mm)
    Minv_direct = sp.cancel(1 / Mm)
    identity = sp.simplify(Minv_direct - (X * (Nn / Mm) + Y)) == 0
    if bez and member and identity and in_S(Minv_direct):
        n_ok += 1
    else:
        id_fail += 1
c.check("constructed coprime pairs (explicit X,Y in S): Bezout holds, NM^-1 in S, M^-1 = X NM^-1 + Y and M^-1 in S",
        id_fail == 0 and n_ok >= 15, f"ok={n_ok}, fail={id_fail}, tried={n_tried}")

# ---------------------------------------------------------------- 3. hundreds of random pairs via zero sets (independent criterion)
# Elements of S built as gain * prod(s - z_i) / prod(s + p_j), deg num <= deg den; zeros known exactly.
# Coprime in S  <=>  no common zero in closed RHP U {inf}.  N/M in S <=> each closed-RHP zero of M (with mult., incl. inf)
# is a zero of N.  M^-1 in S <=> M has no closed-RHP zeros and relative degree 0.
pool_rhp = [0, 1, 2, sp.Rational(1, 1000), sp.I, -sp.I]  # biased to boundary (jw axis, origin, near-origin)
pool_lhp = [-1, -3, -sp.Rational(1, 2)]


def rand_elem():
    zs = []
    for _ in range(int(rng.integers(0, 4))):
        if rng.random() < 0.6:
            zs.append(pool_rhp[int(rng.integers(0, len(pool_rhp)))])
        else:
            zs.append(pool_lhp[int(rng.integers(0, len(pool_lhp)))])
    if sp.I in zs or -sp.I in zs:  # keep real-rational: add conjugate pairs
        zs = [z for z in zs if z not in (sp.I, -sp.I)] + [sp.I, -sp.I]
    reldeg = int(rng.integers(0, 3)) if rng.random() < 0.4 else 0
    return zs, reldeg


def rhp_mult(zs):
    out = {}
    for z in zs:
        if sp.re(z) >= 0:
            out[z] = out.get(z, 0) + 1
    return out


cnt_hyp, cnt_counter, cnt_noncoprime_fail = 0, 0, 0
for _ in range(600):
    zn, rn = rand_elem()
    zm, rm = rand_elem()
    if rng.random() < 0.3:  # bias: make N contain M's zeros so that N/M in S
        zn = zn + zm
        rn = rn + rm
        if any(z in (sp.I, -sp.I) for z in zm) and not any(z in (sp.I, -sp.I) for z in zn):
            zn += [sp.I, -sp.I]
    mn, mm = rhp_mult(zn), rhp_mult(zm)
    common = (set(mn) & set(mm)) or (rn > 0 and rm > 0)
    coprime = not common
    ratio_in_S = all(mn.get(z, 0) >= k for z, k in mm.items()) and rn >= rm
    minv_in_S = (len(mm) == 0) and rm == 0
    if coprime and ratio_in_S:
        cnt_hyp += 1
        if not minv_in_S:
            cnt_counter += 1
    if (not coprime) and ratio_in_S and not minv_in_S:
        cnt_noncoprime_fail += 1
c.check("600 random pairs (boundary-biased zeros): no case with coprime & NM^-1 in S but M^-1 not in S",
        cnt_counter == 0 and cnt_hyp > 50, f"hypothesis met {cnt_hyp} times, violations {cnt_counter}")
c.check("random pairs: non-coprime cases with NM^-1 in S and M^-1 not in S do occur (coprimeness is needed)",
        cnt_noncoprime_fail > 0, f"{cnt_noncoprime_fail} such cases")

# exact spot-check of the zero-set criterion on a few concrete elements, incl. zero at infinity
Nz, Mz = 1 / (s + 1), 1 / (s + 2)  # common zero at infinity -> not coprime; N/M=(s+2)/(s+1) in S; M^-1 improper
c.check("zero-at-infinity case: N=1/(s+1), M=1/(s+2): NM^-1 in S but M^-1 not in S (not coprime at inf)",
        in_S(Nz / Mz) and not in_S(1 / Mz), "")
Xc, Yc = -1, 1
c.check("simple coprime pair N=1/(s+1), M=(s+2)/(s+1), X=-1, Y=1: Bezout and M^-1 = X NM^-1 + Y in S",
        sp.simplify(Xc * Nz + Yc * (s + 2) / (s + 1) - 1) == 0
        and sp.simplify((s + 1) / (s + 2) - (Xc * Nz * (s + 1) / (s + 2) + Yc)) == 0
        and in_S((s + 1) / (s + 2)), "")

# dense-frequency sanity on the counterexample: |N/M|=1 bounded, |M^-1| unbounded near s=1 (not visible on jw!)
wg = np.logspace(-4, 4, 100000)
Mjw = (1j * wg - 1) / (1j * wg + 1)
c.check("counterexample subtlety: |M^-1(jw)|=1 on the jw axis, yet M^-1 not in S (RHP pole) -> membership is about poles",
        np.allclose(np.abs(1 / Mjw), 1.0) and not in_S(Minv), "all-pass inverse")

c.finish()
