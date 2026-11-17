"""Verify 1.12.hard: G = s^3/(s^2-s+1) = N M^{-1}, N = s^3/(s+1)^3, M = (s^2-s+1)/(s+1)^3, Bezout X, Y in S."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.12.hard")
s = sp.symbols("s")
rng = np.random.default_rng(1212)

G = s**3 / (s**2 - s + 1)
N = s**3 / (s + 1) ** 3
M = (s**2 - s + 1) / (s + 1) ** 3
X = (s**3 + 6 * s**2 - 6 * s + 34) / (s + 1) ** 3
Y = (21 * s**2 + 7 * s + 1) / (s + 1) ** 3


def in_S(f):
    """Proper (finite limit at infinity) and all poles in open LHP, decided exactly."""
    f = sp.cancel(sp.together(f))
    num, den = sp.fraction(f)
    proper = sp.degree(num, s) <= sp.degree(den, s)
    poles = sp.Poly(den, s).all_roots()
    stable = all(sp.re(p) < 0 for p in poles)
    return proper and stable, (sp.degree(num, s), sp.degree(den, s), poles)


# 1. factorization reproduces G (exact)
c.check("N/M == G exactly (sympy cancel)", sp.cancel(N / M - G) == 0, str(sp.cancel(N / M)))

# 2. membership in S
for name, f in [("N", N), ("M", M), ("X", X), ("Y", Y)]:
    ok, info = in_S(f)
    c.check(f"{name} in S (proper, poles in open LHP)", ok, f"deg num/den, poles = {info}")

# 3. Bezout identity exact, plus the stated polynomial identity
bez = sp.cancel(X * N + Y * M)
c.check("X N + Y M == 1 exactly", sp.simplify(bez - 1) == 0, str(bez))
poly_lhs = sp.expand(s**3 * (s**3 + 6 * s**2 - 6 * s + 34) + (s**2 - s + 1) * (21 * s**2 + 7 * s + 1))
c.check("polynomial identity equals (s+1)^6", sp.expand(poly_lhs - (s + 1) ** 6) == 0, str(poly_lhs))

# 4. independent Bezout solve: unknown coefficients x(s) deg<=3, y(s) deg<=2 with s^3 x + (s^2-s+1) y = (s+1)^6
xs = sp.symbols("x0:4")
ys = sp.symbols("y0:3")
xp = sum(xs[i] * s ** (3 - i) for i in range(4))
yp = sum(ys[i] * s ** (2 - i) for i in range(3))
eqs = sp.Poly(sp.expand(s**3 * xp + (s**2 - s + 1) * yp - (s + 1) ** 6), s).all_coeffs()
sol = sp.solve(eqs, list(xs) + list(ys), dict=True)
c.check("independent linear solve of Bezout yields unique solution matching claimed X, Y numerators",
        len(sol) == 1
        and sp.expand(xp.subs(sol[0]) - (s**3 + 6 * s**2 - 6 * s + 34)) == 0
        and sp.expand(yp.subs(sol[0]) - (21 * s**2 + 7 * s + 1)) == 0,
        str(sol))

# 5. coprimeness via common closed-RHP-or-infinity zeros (independent criterion)
nN, dN = sp.fraction(sp.cancel(N))
nM, dM = sp.fraction(sp.cancel(M))
g = sp.gcd(sp.Poly(nN, s), sp.Poly(nM, s))
zN = sp.Poly(nN, s).all_roots()
zM = sp.Poly(nM, s).all_roots()
reldegN = sp.degree(dN, s) - sp.degree(nN, s)
reldegM = sp.degree(dM, s) - sp.degree(nM, s)
c.check("N, M share no finite zeros (gcd of numerators = 1) and are not both zero at infinity",
        g.degree() == 0 and not (reldegN > 0 and reldegM > 0),
        f"zeros N {zN}, zeros M {zM}, rel deg N={reldegN}, M={reldegM}")
# no common zero in RHP => inf over closed RHP of |N|+|M| > 0: dense numerical grid in RHP and jw axis
re = np.concatenate([[0.0], np.logspace(-3, 3, 300)])
im = np.concatenate([-np.logspace(3, -3, 300), [0.0], np.logspace(-3, 3, 300)])
SS = re[:, None] + 1j * im[None, :]
Nn = SS**3 / (SS + 1) ** 3
Mn = (SS**2 - SS + 1) / (SS + 1) ** 3
Xn = (SS**3 + 6 * SS**2 - 6 * SS + 34) / (SS + 1) ** 3
Yn = (21 * SS**2 + 7 * SS + 1) / (SS + 1) ** 3
mn = float(np.min(np.abs(Nn) + np.abs(Mn)))
c.check("min over closed-RHP grid (180k pts) of |N|+|M| bounded away from 0", mn > 1e-2, f"min = {mn:.4f}")
err = float(np.max(np.abs(Xn * Nn + Yn * Mn - 1)))
c.check("XN+YM=1 numerically on the RHP grid", err < 1e-9, f"max err {err:.2e}")

# 6. random-point check of G = N/M (avoid poles of G)
pts = rng.normal(size=200) * 5 + 1j * rng.normal(size=200) * 5
Gv = pts**3 / (pts**2 - pts + 1)
NMv = (pts**3 / (pts + 1) ** 3) / ((pts**2 - pts + 1) / (pts + 1) ** 3)
c.check("G = N/M at 200 random complex points", np.max(np.abs(Gv - NMv) / (1 + np.abs(Gv))) < 1e-10,
        f"max rel err {np.max(np.abs(Gv - NMv) / (1 + np.abs(Gv))):.2e}")

# 7. limiting cases
c.check("s->inf: N->1, M->0, X->1, Y->0 (M strictly proper -> G improper)",
        sp.limit(N, s, sp.oo) == 1 and sp.limit(M, s, sp.oo) == 0 and sp.limit(X, s, sp.oo) == 1
        and sp.limit(Y, s, sp.oo) == 0 and sp.limit(G, s, sp.oo) == sp.oo,
        "")
c.check("s=0: N=0, M=1, Y=1 so Bezout holds via YM", N.subs(s, 0) == 0 and M.subs(s, 0) == 1 and Y.subs(s, 0) == 1, "")
# G unstable poles (0.5 +- j0.866) must be zeros of M
gp = sp.Poly(s**2 - s + 1, s).all_roots()
c.check("RHP poles of G are exactly zeros of M (in closed RHP)",
        all(sp.simplify(M.subs(s, p)) == 0 for p in gp) and all(sp.re(p) > 0 for p in gp), str(gp))

c.finish()
