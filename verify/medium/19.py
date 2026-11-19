"""Verify 1.19.medium: (a) y=a11^k x1[0]; (b) xe=(a12 r/((1-a11)(1-a22)), r/(1-a22)), convergence if |aii|<1;
(c) y[k]=8/3-8(1/2)^k+16/3(1/4)^k, monotone, no overshoot, table values, 2% settling at k=8."""

import pathlib
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.19.medium")
rng = np.random.default_rng(1919)


def sim_exact(a11, a12, a22, x0, u, N):
    """Iterate x[k+1]=Ax[k]+Bu[k] with exact Fractions; return list of y[k], k=0..N, and final states."""
    x1, x2 = x0
    ys, xs = [], []
    for k in range(N + 1):
        ys.append(x1)
        xs.append((x1, x2))
        uk = u(k)
        x1, x2 = a11 * x1 + a12 * x2, a22 * x2 + uk
    return ys, xs


# ---------------- Part (a) ----------------
# Exact simulation with random rational parameters, a12 = 0, u = 0, arbitrary x[0]
ok_a = True
worst = ""
for trial in range(200):
    a11 = F(int(rng.integers(-30, 31)), int(rng.integers(1, 20)))
    a22 = F(int(rng.integers(-30, 31)), int(rng.integers(1, 20)))
    x10 = F(int(rng.integers(-50, 51)), int(rng.integers(1, 10)))
    x20 = F(int(rng.integers(-50, 51)), int(rng.integers(1, 10)))
    ys, _ = sim_exact(a11, F(0), a22, (x10, x20), lambda k: F(0), 12)
    for k, yk in enumerate(ys):
        if yk != a11 ** k * x10:
            ok_a = False
            worst = f"trial {trial} k={k}: sim {yk} vs claim {a11**k*x10}"
c.check("(a) y[k]=a11^k x1[0] exactly for 200 random rational (a11,a22,x0), k=0..12", ok_a, worst or "all exact")

# Symbolic: A^k with a12=0 via sympy matrix power (diagonal) and C A^k x0
a11s, a12s, a22s, rs, x10s, x20s = sp.symbols("a11 a12 a22 r x10 x20")
ks = sp.symbols("k", integer=True, nonnegative=True)
Aa = sp.Matrix([[a11s, 0], [0, a22s]])
ya_sym = (sp.Matrix([[1, 0]]) * (Aa ** ks) * sp.Matrix([x10s, x20s]))[0]
c.check("(a) symbolic C A^k x0 with a12=0 equals a11^k x10", sp.simplify(ya_sym - a11s ** ks * x10s) == 0, str(ya_sym))

# Special case: a11 = 0 -> y[0]=x1[0], y[k]=0 for k>=1 (0^0 = 1 convention)
ys0, _ = sim_exact(F(0), F(0), F(1, 2), (F(3), F(7)), lambda k: F(0), 5)
c.check("(a) limiting case a11=0: y=[x10,0,0,...] (0^0=1)", ys0 == [F(3)] + [F(0)] * 5, str(ys0))

# ---------------- Part (b) ----------------
A = sp.Matrix([[a11s, a12s], [0, a22s]])
Bm = sp.Matrix([0, 1])
sol = sp.solve(list((sp.eye(2) - A) * sp.Matrix(sp.symbols("e1 e2")) - Bm * rs), sp.symbols("e1 e2"), dict=True)
e1, e2 = sp.symbols("e1 e2")
claim_xe = sp.Matrix([a12s * rs / ((1 - a11s) * (1 - a22s)), rs / (1 - a22s)])
c.check(
    "(b) sympy solve of (I-A)xe=Br gives unique solution equal to claimed xe",
    len(sol) == 1 and sp.simplify(sol[0][e1] - claim_xe[0]) == 0 and sp.simplify(sol[0][e2] - claim_xe[1]) == 0,
    str(sol),
)
c.check(
    "(b) claimed xe satisfies x = A x + B r symbolically",
    sp.simplify(A * claim_xe + Bm * rs - claim_xe) == sp.zeros(2, 1),
    "",
)
detIA = sp.factor((sp.eye(2) - A).det())
c.check("(b) det(I-A) = (1-a11)(1-a22)", sp.simplify(detIA - (1 - a11s) * (1 - a22s)) == 0, str(detIA))

# Singular cases: a11=1 -> no unique equilibrium
sing = sp.solve(list((sp.eye(2) - A.subs(a11s, 1)) * sp.Matrix([e1, e2]) - Bm * rs), [e1, e2], dict=True)
# with a11=1, a12!=0, r!=0: no solution
sing_num = sp.solve(
    list((sp.eye(2) - A.subs({a11s: 1, a12s: 2, a22s: sp.Rational(1, 2)})) * sp.Matrix([e1, e2]) - Bm * 3), [e1, e2], dict=True
)
sing_cont = sp.solve(
    list((sp.eye(2) - A.subs({a11s: 1, a12s: 0, a22s: sp.Rational(1, 2)})) * sp.Matrix([e1, e2]) - Bm * 3), [e1, e2], dict=True
)
c.check(
    "(b) a11=1: either no equilibrium (a12 r != 0) or a continuum (a12=0)",
    sing_num == [] and len(sing_cont) == 1 and e1 not in sing_cont[0],
    f"a12=2,r=3 -> {sing_num}; a12=0 -> {sing_cont}",
)

# Symbolic A^k formula: off diagonal a12 s_k, s_k = (a11^k - a22^k)/(a11-a22)
ok_pow = True
for kk in range(0, 9):
    Ak = A ** kk
    sk = sp.Add(*[a11s ** j * a22s ** (kk - 1 - j) for j in range(kk)]) if kk > 0 else 0
    closed = sp.cancel((a11s ** kk - a22s ** kk) / (a11s - a22s)) if kk > 0 else 0
    good = (
        sp.expand(Ak[0, 0] - a11s ** kk) == 0
        and sp.expand(Ak[1, 1] - a22s ** kk) == 0
        and Ak[1, 0] == 0
        and sp.expand(Ak[0, 1] - a12s * sk) == 0
        and sp.expand(sk - closed) == 0
        and sp.expand(sk.subs(a22s, a11s) - kk * a11s ** (kk - 1) if kk > 0 else 0) == 0
    )
    ok_pow = ok_pow and good
c.check("(b) A^k = [[a11^k, a12 s_k],[0,a22^k]] with s_k sum / closed form / repeated-root k a^(k-1), k=0..8", ok_pow, "")

# Convergence from random initial conditions, |aii|<1, incl. edge cases near 1, equal eigenvalues, negative
cases = []
for _ in range(300):
    kind = rng.integers(0, 4)
    if kind == 0:
        a11, a22 = rng.uniform(-0.999, 0.999, 2)
    elif kind == 1:
        a11 = a22 = rng.choice([-1, 1]) * rng.uniform(0.9, 0.995)
    elif kind == 2:
        a11, a22 = rng.choice([-1, 1], 2) * rng.uniform(0.95, 0.995, 2)
    else:
        a11 = a22 = rng.uniform(-0.5, 0.5)
    a12 = rng.choice([1, 10, 100]) * rng.standard_normal()
    r = rng.standard_normal() * 5
    x0 = rng.standard_normal(2) * 100
    cases.append((a11, a12, a22, r, x0))
va11 = np.array([cc[0] for cc in cases])
va12 = np.array([cc[1] for cc in cases])
va22 = np.array([cc[2] for cc in cases])
vr = np.array([cc[3] for cc in cases])
vx1 = np.array([cc[4][0] for cc in cases])
vx2 = np.array([cc[4][1] for cc in cases])
for _ in range(20000):  # vectorized over all 300 cases, direct simulation of the recursion
    vx1, vx2 = va11 * vx1 + va12 * vx2, va22 * vx2 + vr
xe1v = va12 * vr / ((1 - va11) * (1 - va22))
xe2v = vr / (1 - va22)
errv = np.maximum(np.abs(vx1 - xe1v), np.abs(vx2 - xe2v)) / (1 + np.maximum(np.abs(xe1v), np.abs(xe2v)))
worst_err = float(np.max(errv))
ok_conv = bool(np.all(errv < 1e-6))
c.check("(b) 300 random cases |aii|<1 (near 1, repeated, negative): simulated x[20000] -> claimed xe", ok_conv, f"worst rel err {worst_err:.2e}")

# Counter-test: if one |aii|>=1, convergence must fail (sanity that test is discriminating)
An = np.array([[1.01, 1.0], [0.0, 0.5]])
x = np.array([1.0, 0.0])
for _ in range(2000):
    x = An @ x + np.array([0.0, 1.0])
c.check("(b) discriminating: a11=1.01 diverges (so convergence really needs |aii|<1)", np.abs(x[0]) > 1e6, f"|x1|={abs(x[0]):.2e}")

# ---------------- Part (c) ----------------
a11, a12, a22 = F(1, 2), F(1), F(1, 4)
N = 200
ys, xs = sim_exact(a11, a12, a22, (F(0), F(0)), lambda k: F(1), N)
claim = lambda k: F(8, 3) - 8 * F(1, 2) ** k + F(16, 3) * F(1, 4) ** k  # noqa: E731
c.check("(c) closed form equals exact Fraction simulation for k=0..200", all(ys[k] == claim(k) for k in range(N + 1)), f"y[3]={ys[3]}")

table = [F(0), F(0), F(1), F(7, 4), F(35, 16), F(155, 64), F(651, 256), F(2667, 1024), F(10795, 4096), F(43435, 16384), F(174251, 65536)]
mism = [(k, ys[k], table[k]) for k in range(11) if ys[k] != table[k]]
c.check("(c) every exact table entry k=0..10 equals exact simulation", not mism, str(mism) if mism else "all 11 match")

dec = ["0", "0", "1.0000", "1.7500", "2.1875", "2.4219", "2.5430", "2.6045", "2.6355", "2.6511", "2.6589"]
dmism = []
for k in range(11):
    v = ys[k]
    if k < 2:
        if v != 0:
            dmism.append((k, float(v), dec[k]))
    else:
        # exact rounding to 4 decimals: |v - d| <= 0.00005 with v exact
        d = F(dec[k])
        if not abs(v - d) <= F(5, 100000):
            dmism.append((k, float(v), dec[k]))
c.check("(c) every decimal table entry is the 4-decimal rounding of the exact value", not dmism, str(dmism) if dmism else "all match")
infinity_table_entry = F("2.6667")
c.check("(c) table infinity entry: 2.6667 rounds 8/3", abs(F(8, 3) - infinity_table_entry) <= F(5, 100000), "")

# x_e consistency with (b)
xe1 = a12 * 1 / ((1 - a11) * (1 - a22))
xe2 = F(1) / (1 - a22)
c.check("(c) xe=(8/3,4/3) from (b) formula and matches limit", (xe1, xe2) == (F(8, 3), F(4, 3)), f"{xe1},{xe2}")
# x2 closed form
c.check(
    "(c) x2[k]=4/3(1-(1/4)^k) exactly, k=0..200",
    all(xs[k][1] == F(4, 3) * (1 - F(1, 4) ** k) for k in range(N + 1)),
    "",
)

# general distinct-eigenvalue step formula vs exact simulation on random rational params
ok_gen = True
for _ in range(150):
    p = [F(int(rng.integers(-19, 20)), 20) for _ in range(2)]
    if p[0] == p[1]:
        continue
    b11, b22 = p
    b12 = F(int(rng.integers(-9, 10)), int(rng.integers(1, 5)))
    r = F(int(rng.integers(-9, 10)), int(rng.integers(1, 5)))
    yg, _ = sim_exact(b11, b12, b22, (F(0), F(0)), lambda k, r=r: r, 15)
    for k in range(16):
        f = b12 * r / ((1 - b11) * (1 - b22)) * (1 - ((1 - b22) * b11 ** k - (1 - b11) * b22 ** k) / (b11 - b22))
        if f != yg[k]:
            ok_gen = False
c.check("(c) general step formula matches exact sim for 150 random rational (a11!=a22), k=0..15", ok_gen, "")

# monotone, increments
inc_ok = all(ys[k + 1] - ys[k] == 4 * F(1, 2) ** k - 4 * F(1, 4) ** k and ys[k + 1] >= ys[k] for k in range(N))
c.check("(c) increments = 4(1/2)^k-4(1/4)^k >= 0 exactly for k=0..199 (monotone)", inc_ok, "")
c.check("(c) no overshoot: y[k] <= 8/3 for all k<=200 (exact)", max(ys) <= F(8, 3), f"max={float(max(ys)):.6f}")
# symbolic proof of no overshoot for all k: 8/3-y = 8 (1/2)^k (1 - (2/3)(1/2)^k) >= 0
kk = sp.symbols("k", integer=True, nonnegative=True)
gap = sp.Rational(8, 3) - (sp.Rational(8, 3) - 8 * sp.Rational(1, 2) ** kk + sp.Rational(16, 3) * sp.Rational(1, 4) ** kk)
c.check(
    "(c) symbolic: 8/3 - y[k] = 8(1/2)^k(1-(2/3)(1/2)^k) (nonneg for all k)",
    sp.simplify(gap - 8 * sp.Rational(1, 2) ** kk * (1 - sp.Rational(2, 3) * sp.Rational(1, 2) ** kk)) == 0,
    "",
)
# 2% settling: first index after which |y-8/3| <= 0.02*8/3 forever
band = F(2, 100) * F(8, 3)
inside = [abs(ys[k] - F(8, 3)) <= band for k in range(N + 1)]
first = next(k for k in range(N + 1) if all(inside[k:]))
c.check("(c) 2% settling index is exactly k=8 (y[7] outside, y[8..] inside)", first == 8, f"first={first}, y7={float(ys[7]):.4f}, y8={float(ys[8]):.4f}, thr={float(F(98,100)*F(8,3)):.4f}")
# relative degree 2
Cn = np.array([1.0, 0.0])
Anc = np.array([[0.5, 1.0], [0.0, 0.25]])
Bn = np.array([0.0, 1.0])
CB, CAB = Cn @ Bn, Cn @ Anc @ Bn
c.check("(c) CB = 0 and CAB = a12 = 1 (relative degree 2, y[0]=y[1]=0)", CB == 0 and CAB == 1 and ys[0] == 0 and ys[1] == 0 and ys[2] == 1, f"CB={CB}, CAB={CAB}")
# convergence rate: (8/3 - y[k+1])/(8/3 - y[k]) -> 1/2
ratio = (F(8, 3) - ys[60]) / (F(8, 3) - ys[59])
c.check("(c) geometric convergence ratio -> 0.5 (slow eigenvalue)", abs(float(ratio) - 0.5) < 1e-12, f"ratio={float(ratio):.15f}")

# Float numpy sim independent check (different arithmetic)
An = np.array([[0.5, 1.0], [0.0, 0.25]])
x = np.zeros(2)
yf = []
for k in range(11):
    yf.append(x[0])
    x = An @ x + np.array([0.0, 1.0])
c.check("(c) float sim matches table decimals within 5e-5", np.allclose(yf, [float(F(d)) for d in dec], atol=5.0001e-5), str(np.round(yf, 4)))

# limiting case: a11->a22 limit of the general formula exists (repeated root), check vs sim
a = sp.symbols("a")
gen = a12s * rs / ((1 - a11s) * (1 - a22s)) * (1 - ((1 - a22s) * a11s ** 5 - (1 - a11s) * a22s ** 5) / (a11s - a22s))
lim = sp.limit(gen.subs({a12s: 1, rs: 1, a22s: sp.Rational(1, 3)}), a11s, sp.Rational(1, 3))
yrep, _ = sim_exact(F(1, 3), F(1), F(1, 3), (F(0), F(0)), lambda k: F(1), 5)
c.check("(c) limiting case a11->a22=1/3: limit of general formula equals repeated-root sim at k=5", sp.Rational(yrep[5].numerator, yrep[5].denominator) == lim, f"{lim} vs {yrep[5]}")
# dimension/scale: linearity in r
ys2, _ = sim_exact(a11, a12, a22, (F(0), F(0)), lambda k: F(3), 30)
c.check("(c) scaling: step of size r=3 gives 3*y[k] (linear in r, dimensionally consistent)", all(ys2[k] == 3 * ys[k] for k in range(31)), "")

c.finish()
