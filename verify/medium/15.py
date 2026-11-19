"""Verify 1.15.medium: C(s)=300(s+3)/(s+30) for P=1/s^2 is proper, internally stabilizing, sup_{w<=1}|S|=|S(j1)|=0.03263<0.05, ||S||_inf=1.2837<1.4 at w=17.97."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.15.medium")

s = sp.symbols("s")
x = sp.symbols("x", real=True)
w = sp.symbols("omega", real=True)
nP, dP = sp.Integer(1), s**2
nC, dC = 300 * (s + 3), s + 30

# ---------------- properness ----------------
c.check("C proper: deg num <= deg den", sp.degree(nC, s) <= sp.degree(dC, s), f"{sp.degree(nC, s)} <= {sp.degree(dC, s)}")

# ---------------- closed loop polynomial and internal stability ----------------
phi = sp.Poly(sp.expand(dP * dC + nP * nC), s)
c.check("characteristic polynomial = s^3+30s^2+300s+900", phi.as_expr() - (s**3 + 30 * s**2 + 300 * s + 900) == 0, str(phi.as_expr()))
roots = np.roots([float(v) for v in phi.all_coeffs()])
c.check("all closed-loop poles in open LHP", np.all(roots.real < 0), f"{np.sort_complex(roots)}")
claimed = np.array([-5.358, -12.321 + 4.020j, -12.321 - 4.020j])
match = all(np.min(np.abs(roots - r)) < 1e-3 for r in claimed)
c.check("closed-loop poles match claimed -5.358, -12.321+-4.020j (3 decimals)", match, f"{roots}")
a2, a1, a0 = [phi.all_coeffs()[i] for i in (1, 2, 3)]
c.check("Routh (exact): a2,a1,a0 > 0 and a2*a1 > a0", a2 > 0 and a1 > 0 and a0 > 0 and a2 * a1 > a0, f"{a2}*{a1}={a2 * a1} vs {a0}")
# coprimeness: no common root between nP*nC and dP*dC
g = sp.gcd(sp.expand(nP * nC), sp.expand(dP * dC))
c.check("no pole-zero cancellation in PC: gcd(nP nC, dP dC) = 1", sp.degree(g, s) == 0, f"gcd={g}")
c.check("phi(0) != 0 (no cancellation of P's poles at 0)", phi.eval(0) != 0, f"phi(0)={phi.eval(0)}")
P = nP / dP
C = nC / dC
gof = {
    "S": 1 / (1 + P * C),
    "PS": P / (1 + P * C),
    "CS": C / (1 + P * C),
    "T": P * C / (1 + P * C),
}
claimed_gof = {
    "S": s**2 * (s + 30) / phi.as_expr(),
    "PS": (s + 30) / phi.as_expr(),
    "CS": 300 * s**2 * (s + 3) / phi.as_expr(),
    "T": 300 * (s + 3) / phi.as_expr(),
}
for name, H in gof.items():
    Hc = sp.cancel(sp.together(H))
    num, den = sp.fraction(Hc)
    dr = np.roots([float(v) for v in sp.Poly(den, s).all_coeffs()])
    proper = sp.degree(num, s) <= sp.degree(den, s)
    same = sp.simplify(Hc - claimed_gof[name]) == 0
    c.check(f"{name}: proper, all poles in open LHP, equals claimed expression",
            proper and np.all(dr.real < 0) and same, f"poles={np.round(dr, 4)}, same={same}")

# ---------------- exact |S|^2 ----------------
Sjw = (s**2 * (s + 30) / phi.as_expr()).subs(s, sp.I * w)
num_c, den_c = sp.fraction(sp.together(Sjw))
N_direct = sp.expand(sp.re(sp.expand(num_c)) ** 2 + sp.im(sp.expand(num_c)) ** 2)
D_direct = sp.expand(sp.re(sp.expand(den_c)) ** 2 + sp.im(sp.expand(den_c)) ** 2)
Nx = sp.Poly(sp.expand(N_direct.subs(w, sp.sqrt(x))), x)
Dx = sp.Poly(sp.expand(D_direct.subs(w, sp.sqrt(x))), x)
c.check("|S|^2 numerator = x^2(x+900) (exact)", sp.expand(Nx.as_expr() - x**2 * (x + 900)) == 0, str(Nx.as_expr()))
c.check("|S|^2 denominator = x^3+300x^2+36000x+810000 (exact)",
        sp.expand(Dx.as_expr() - (x**3 + 300 * x**2 + 36000 * x + 810000)) == 0, str(Dx.as_expr()))
R = Nx.as_expr() / Dx.as_expr()
dR_num = sp.factor(sp.numer(sp.together(sp.diff(R, x))))
c.check("derivative numerator = -600 x (x^3-120x^2-58050x-2430000) (exact)",
        sp.expand(dR_num - (-600 * x * (x**3 - 120 * x**2 - 58050 * x - 2430000))) == 0, str(dR_num))
crit = [r for r in sp.real_roots(sp.Poly(x**3 - 120 * x**2 - 58050 * x - 2430000, x)) if r > 0]
xs = float(crit[0]) if crit else float("nan")
c.check("cubic has exactly one positive root x*=323.008, w*=17.972",
        len(crit) == 1 and abs(xs - 323.008) < 5e-4 and abs(np.sqrt(xs) - 17.972) < 5e-4, f"x*={xs:.6f}, w*={np.sqrt(xs):.6f}")

# ---------------- low frequency spec, exact ----------------
S1sq = R.subs(x, 1)
c.check("|S(j1)|^2 = 901/846301 exactly", S1sq == sp.Rational(901, 846301), str(S1sq))
c.check("|S(j1)| = 0.03263 (4 sig figs)", abs(float(sp.sqrt(S1sq)) - 0.03263) < 5e-6, f"{float(sp.sqrt(S1sq)):.7f}")
# |S|^2 < 1/400 on [0,1]  <=>  400N - D < 0 on [0,1]
q = sp.Poly(400 * Nx.as_expr() - Dx.as_expr(), x)
rts01 = [r for r in sp.real_roots(q) if 0 <= r <= 1]
c.check("exact: 400 N(x) - D(x) has no root in [0,1] and is negative at x=0,1 (so |S|<0.05 strictly on [0,1])",
        len(rts01) == 0 and q.eval(0) < 0 and q.eval(1) < 0, f"roots in [0,1]: {rts01}, q(0)={q.eval(0)}, q(1)={q.eval(1)}")
# sup on [0,1] is at w=1: R increasing on (0,1) since no critical point there
crit01 = [r for r in sp.real_roots(sp.Poly(dR_num, x)) if 0 < r < 1]
c.check("exact: no critical point of |S|^2 in (0,1), R(0)=0 < R(1) -> sup on [0,1] at w=1",
        len(crit01) == 0 and R.subs(x, 0) == 0 and R.subs(x, 1) > 0, f"crit in (0,1): {crit01}")

# numeric dense grid
Lf = lambda ww: 300 * (1j * ww + 3) / ((1j * ww) ** 2 * (1j * ww + 30))  # noqa: E731
Sabs = lambda ww: np.abs(1 / (1 + Lf(ww)))  # noqa: E731
wl = np.linspace(1e-6, 1, 200001)
Sl = Sabs(wl)
c.check("dense grid [0,1]: max |S| = |S(j1)| < 0.05 and increasing", np.argmax(Sl) == wl.size - 1 and Sl.max() < 0.05 and np.all(np.diff(Sl) > 0),
        f"max={Sl.max():.6f}")
bound = np.sqrt(901) / 870 * wl**2
c.check("bound |S| <= sqrt(901)/870 w^2 on [0,1] (grid) and sqrt(901)/870 < 0.05",
        np.all(Sl <= bound * (1 + 1e-12)) and np.sqrt(901) / 870 < 0.05, f"sqrt(901)/870={np.sqrt(901) / 870:.7f}")
rounded_bound_0346 = sp.Rational(346, 10000) * 870
rounded_bound_0345 = sp.Rational(345, 10000) * 870
c.check("correct outward-rounded bound sqrt(901)/870 < 0.0346 (exact)",
        sp.Integer(901) < rounded_bound_0346**2)
c.check("negative control: inward-rounded upper bound 0.0345 is false",
        sp.Integer(901) > rounded_bound_0345**2)

# ---------------- peak sensitivity ----------------
wg = np.logspace(-4, 5, 300001)
Sg = Sabs(wg)
i = int(np.argmax(Sg))
res = minimize_scalar(lambda ww: -Sabs(ww), bounds=(wg[max(i - 1, 0)], wg[min(i + 1, wg.size - 1)]), method="bounded", options={"xatol": 1e-12})
Smax, wmax = -res.fun, res.x
c.check("dense grid + refinement: ||S||_inf = 1.28365 at w = 17.97", abs(Smax - 1.28365) < 5e-6 and abs(wmax - 17.97) < 5e-3,
        f"||S||={Smax:.7f} at w={wmax:.5f}")
c.check("||S||_inf < 1.4 (numeric)", Smax < 1.4, f"{Smax:.6f}")
q2 = sp.Poly(25 * Nx.as_expr() - 49 * Dx.as_expr(), x)
rpos = [r for r in sp.real_roots(q2) if r >= 0]
c.check("exact: 25N - 49D < 0 for all x >= 0 (|S|^2 < 1.96 strictly everywhere)",
        len(rpos) == 0 and q2.eval(0) < 0 and sp.LC(q2) < 0, f"nonneg roots={rpos}, lead={sp.LC(q2)}")
Rstar = R.subs(x, crit[0]) if crit else sp.nan
c.check("exact value at x*: sqrt(R(x*)) = 1.28365", abs(float(sp.sqrt(sp.N(Rstar, 30))) - 1.28365) < 5e-6, f"{sp.N(sp.sqrt(Rstar), 12)}")

# ---------------- limits and table ----------------
c.check("limits: |S(j0)|=0, |S(j inf)|=1", R.subs(x, 0) == 0 and sp.limit(R, x, sp.oo) == 1, "")
xc = brentq(lambda ww: Sabs(ww) - 1, 1, 17, xtol=1e-13)
c.check("|S| crosses 1 at w = 8.80 (and exact x = 30+sqrt(2250))", abs(xc - 8.80) < 5e-3 and abs(xc**2 - (30 + np.sqrt(2250))) < 1e-8,
        f"w={xc:.6f}")
tw = np.array([0.1, 0.5, 1, 2, 5, 8.80, 10, 17.97, 25, 50, 100])
tv = ["0.00033", "0.0083", "0.0326", "0.123", "0.550", "1.000", "1.090", "1.284", "1.244", "1.099", "1.029"]
bad = []
for ww, txt in zip(tw, tv):
    tol = 0.5 * 10 ** (-len(txt.split(".")[1])) * 1.001
    if abs(Sabs(ww) - float(txt)) > tol:
        bad.append(f"w={ww}: claimed {txt}, true {Sabs(ww):.6f}")
c.check("tabulated |S| values match to displayed precision", len(bad) == 0, "; ".join(bad) if bad else "ok")

# ---------------- loop numbers ----------------
wc = brentq(lambda ww: np.abs(Lf(ww)) - 1, 1, 100, xtol=1e-13)
pm = 180 + np.degrees(np.angle(Lf(wc)))
c.check("crossover 9.92 rad/s, PM 54.9 deg", abs(wc - 9.92) < 5e-3 and abs(pm - 54.9) < 0.05, f"wc={wc:.5f}, PM={pm:.4f}")
wp = np.logspace(-4, 6, 200001)
ph = -180 + np.degrees(np.arctan(wp / 3) - np.arctan(wp / 30))
c.check("phase > -180 deg for all w>0 (infinite GM)", np.all(ph > -180), f"min phase={ph.min():.6f}")
c.check("design numbers: arcsin(9/11)=54.9deg, 2arcsin(1/2.8)~42deg, |L(j1)|>=21",
        abs(np.degrees(np.arcsin(9 / 11)) - 54.9) < 0.05 and abs(np.degrees(2 * np.arcsin(1 / 2.8)) - 42) < 0.5 and np.abs(Lf(1.0)) >= 21,
        f"{np.degrees(np.arcsin(9 / 11)):.3f}, {np.degrees(2 * np.arcsin(1 / 2.8)):.3f}, |L(j1)|={np.abs(Lf(1.0)):.3f}")

# ---------------- Bode sensitivity integral (independent check): rel deg 2, no RHP poles => int ln|S| dw = 0
I1, _ = quad(lambda ww: np.log(Sabs(ww)), 0, 50, limit=500)
I2, _ = quad(lambda ww: np.log(Sabs(ww)), 50, np.inf, limit=500)
c.check("Bode integral int_0^inf ln|S| dw = 0", abs(I1 + I2) < 1e-6, f"{I1 + I2:.3e}")

# ---------------- time-domain sanity: closed-loop step response bounded and settles (T(0)=1)
A = np.array([[-30.0, -300.0, -900.0], [1, 0, 0], [0, 1, 0]])
B = np.array([1.0, 0, 0])
Cm = np.array([0, 300.0, 900.0])
dt, n = 1e-4, 50000
from scipy.linalg import expm  # noqa: E402
Ad = expm(A * dt)
Bd = np.linalg.solve(A, (Ad - np.eye(3)) @ B)
xst = np.zeros(3)
for _ in range(n):
    xst = Ad @ xst + Bd
y_end = Cm @ xst
c.check("step response of T reaches 1 by t=5 s (stable, T(0)=1)", abs(y_end - 1) < 1e-6, f"y(5)={y_end:.8f}")

c.finish()
