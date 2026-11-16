"""Verify 1.31.medium: eigenvalues 3/16 +- i sqrt(23)/16, stable iff a<1 and ab<1 (a,b>0), +10% G transient numbers."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.31.medium")

a_s, b_s, lam, z = sp.symbols("a b lambda z")
A_sym = sp.Matrix([[a_s, a_s], [a_s * b_s - b_s, a_s * b_s]])
B_sym = sp.Matrix([a_s, a_s * b_s])

# ---------- 1. Eigenvalues (exact) ----------
a0, b0 = sp.Rational(1, 4), sp.Rational(1, 2)
A0 = A_sym.subs({a_s: a0, b_s: b0})
ev = list(A0.eigenvals().keys())
claimed = {sp.Rational(3, 16) + sp.I * sp.sqrt(23) / 16, sp.Rational(3, 16) - sp.I * sp.sqrt(23) / 16}
c.check(
    "exact eigenvalues at a=1/4,b=1/2 equal 3/16 +- i sqrt(23)/16",
    all(any(sp.simplify(e - cl) == 0 for e in ev) for cl in claimed) and len(ev) == 2,
    f"sympy eigenvals={ev}",
)
mods = [sp.nsimplify(sp.sqrt(sp.expand(e * sp.conjugate(e)))) for e in ev]
c.check(
    "|lambda| = 1/(2 sqrt 2) exactly",
    all(sp.simplify(m - 1 / (2 * sp.sqrt(2))) == 0 for m in mods),
    f"|lambda|={mods}, float={float(mods[0]):.6f}",
)
# generic char poly vs claimed formula
cp = sp.expand(A_sym.charpoly(lam).as_expr())
c.check(
    "char poly = lambda^2 - a(1+b) lambda + ab (generic a,b)",
    sp.simplify(cp - (lam**2 - a_s * (1 + b_s) * lam + a_s * b_s)) == 0,
    f"charpoly={cp}",
)
# numeric eigenvalues from numpy, random a,b, vs claimed closed form
rng = np.random.default_rng(31)
maxerr = 0.0
for _ in range(300):
    av, bv = rng.uniform(-3, 3, 2)
    An = np.array([[av, av], [av * bv - bv, av * bv]])
    en = np.sort_complex(np.linalg.eigvals(An).astype(complex))
    disc = complex(av**2 * (1 + bv) ** 2 - 4 * av * bv)
    ec = np.sort_complex(np.array([(av * (1 + bv) + np.sqrt(disc)) / 2, (av * (1 + bv) - np.sqrt(disc)) / 2]))
    maxerr = max(maxerr, np.max(np.abs(en - ec)))
c.check("closed-form eigenvalue formula matches numpy on 300 random (a,b)", maxerr < 1e-9, f"max err={maxerr:.2e}")

# ---------- 2. Stability region (a,b>0): |lambda|<1 iff a<1 and ab<1 ----------
def stable_numeric(av, bv):
    An = np.array([[av, av], [av * bv - bv, av * bv]])
    return np.max(np.abs(np.linalg.eigvals(An))) < 1


rng2 = np.random.default_rng(3131)
mismatch = 0
N = 0
pts = []
# grid + random, biased toward boundaries a=1 and ab=1
for av in np.linspace(0.01, 3, 120):
    for bv in np.linspace(0.01, 6, 120):
        pts.append((av, bv))
for _ in range(4000):
    av = 1 + rng2.normal(0, 0.02) if rng2.random() < 0.5 else rng2.uniform(0.01, 3)
    bv = rng2.uniform(0.01, 8)
    pts.append((abs(av) + 1e-4, bv))
for _ in range(4000):
    av = rng2.uniform(0.05, 3)
    bv = (1 + rng2.normal(0, 0.02)) / av
    pts.append((av, abs(bv) + 1e-4))
for av, bv in pts:
    claim = (av < 1) and (av * bv < 1)
    margin = min(abs(av - 1), abs(av * bv - 1))
    if margin < 1e-9:
        continue
    N += 1
    if claim != stable_numeric(av, bv):
        mismatch += 1
c.check("stability region a<1 & ab<1 matches eigenvalue sweep (a,b>0)", mismatch == 0 and N > 20000,
        f"{mismatch} mismatches of {N} points")

# exact boundary decisions with sympy
def max_mod_exact(av, bv):
    Am = A_sym.subs({a_s: av, b_s: bv})
    return [sp.nsimplify(sp.Abs(e)) for e in Am.eigenvals().keys()]


# a = 1 boundary (b=1/2): eigenvalue exactly 1 -> not strictly stable
mm = max_mod_exact(sp.Integer(1), sp.Rational(1, 2))
c.check("a=1 (b=1/2) is excluded: some |lambda| == 1 exactly", any(sp.simplify(m - 1) == 0 for m in mm), f"{mm}")
# ab = 1 boundary (a=1/2, b=2): complex pair on unit circle exactly
mm = max_mod_exact(sp.Rational(1, 2), sp.Integer(2))
c.check("ab=1 (a=1/2,b=2) is excluded: |lambda| == 1 exactly", all(sp.simplify(m - 1) == 0 for m in mm), f"{mm}")
# just inside / just outside, exact rationals
eps = sp.Rational(1, 10**6)
inside = max_mod_exact(1 - eps, sp.Rational(1, 2))
outside = max_mod_exact(1 + eps, sp.Rational(1, 2))
c.check("a=1-1e-6 stable, a=1+1e-6 unstable (exact)",
        all(sp.Lt(m, 1) == sp.true for m in inside) and any(sp.Gt(m, 1) == sp.true for m in outside),
        f"inside={[float(m) for m in inside]}, outside={[float(m) for m in outside]}")
inside = max_mod_exact(sp.Rational(1, 2), 2 - eps)
outside = max_mod_exact(sp.Rational(1, 2), 2 + eps)
c.check("ab=1-: stable, ab=1+: unstable (exact, a=1/2)",
        all(sp.Lt(m, 1) == sp.true for m in inside) and any(sp.Gt(m, 1) == sp.true for m in outside),
        f"inside={[float(m) for m in inside]}, outside={[float(m) for m in outside]}")
# Jury conditions derived symbolically: 1-T+D, 1+T+D, 1-D
T, D = a_s * (1 + b_s), a_s * b_s
c.check("Jury 1-T+D simplifies to 1-a", sp.simplify(1 - T + D - (1 - a_s)) == 0, f"1-T+D={sp.simplify(1 - T + D)}")
# Complex-root condition
c.check("complex roots at a=1/4,b=1/2 (a(1+b)^2 < 4b)", sp.Rational(9, 16) < 2 and all(sp.im(e) != 0 for e in ev),
        "a(1+b)^2=9/16 vs 4b=2")

# ---------- 3. Equilibrium (exact) ----------
G = sp.symbols("G", positive=True)
Ce, Ie = sp.symbols("Ce Ie")
sol = sp.solve(list(A_sym * sp.Matrix([Ce, Ie]) + B_sym * G - sp.Matrix([Ce, Ie])), [Ce, Ie], dict=True)[0]
sol0 = {k: sp.simplify(v.subs({a_s: a0, b_s: b0})) for k, v in sol.items()}
Ye = sp.simplify(sol0[Ce] + sol0[Ie] + G)
c.check("equilibrium C=G/3, I=0, Y=4G/3 (solve x=Ax+BG)",
        sp.simplify(sol0[Ce] - G / 3) == 0 and sp.simplify(sol0[Ie]) == 0 and sp.simplify(Ye - 4 * G / 3) == 0,
        f"C={sol0[Ce]}, I={sol0[Ie]}, Y={Ye}")
c.check("generic equilibrium C=aG/(1-a), Y=G/(1-a)",
        sp.simplify(sol[Ce] - a_s * G / (1 - a_s)) == 0 and sp.simplify(sol[Ce] + sol[Ie] + G - G / (1 - a_s)) == 0,
        f"C={sp.simplify(sol[Ce])}, I={sp.simplify(sol[Ie])}")
c.check("after +10%: C=0.3667G0, Y=1.4667G0, dY=0.1333G0",
        abs(float(sol0[Ce].subs(G, 1.1)) - 0.3667) < 5e-5 and abs(float(Ye.subs(G, 1.1)) - 1.4667) < 5e-5
        and abs(float(Ye.subs(G, 1.1) - Ye.subs(G, 1)) - 0.1333) < 5e-5,
        f"C={float(sol0[Ce].subs(G, 1.1)):.5f}, Y={float(Ye.subs(G, 1.1)):.5f}")

# ---------- 4. Direct simulation of the matrix recursion ----------
af, bf = 0.25, 0.5
A = np.array([[af, af], [af * bf - bf, af * bf]])
Bv = np.array([af, af * bf])
G0 = 1.0
x = np.array([G0 / 3, 0.0])  # old equilibrium
x_ss = A @ x + Bv * G0
c.check("old equilibrium is a fixed point of the simulation", np.allclose(x_ss, x, atol=1e-15), f"{x_ss}")
Tn = 60
Cs, Is, Ys = [], [], []
for t in range(Tn):
    Gt = 1.1 * G0
    Cs.append(x[0]); Is.append(x[1]); Ys.append(x[0] + x[1] + Gt)
    x = A @ x + Bv * Gt
dC = np.array(Cs) - G0 / 3
dI = np.array(Is)
dY = np.array(Ys) - 4 * G0 / 3
dYf = 0.4 / 3
c.check("simulation converges to new equilibrium (dC->0.1/3, dI->0, dY->0.4/3)",
        abs(dC[-1] - 0.1 / 3) < 1e-12 and abs(dI[-1]) < 1e-12 and abs(dY[-1] - dYf) < 1e-12,
        f"dC={dC[-1]:.6f}, dI={dI[-1]:.2e}, dY={dY[-1]:.6f}")

tabC = [0, 0.0250, 0.0344, 0.0348, 0.0337, 0.0333, 0.0333]
tabI = [0, 0.0125, 0.0047, 0.0002, -0.0005, -0.0002, -0.00002]
tabY = [0.1000, 0.1375, 0.1391, 0.1350, 0.1332, 0.1331, 0.1333]
errC = max(abs(dC[t] - tabC[t]) for t in range(7))
errY = max(abs(dY[t] - tabY[t]) for t in range(7))
errI = max(abs(dI[t] - tabI[t]) for t in range(6))
c.check("table dC[0..6] matches simulation to 4 dp", errC <= 5.01e-5, f"sim={np.round(dC[:7], 5)}, max err={errC:.2e}")
c.check("table dY[0..6] matches simulation to 4 dp", errY <= 5.01e-5, f"sim={np.round(dY[:7], 5)}, max err={errY:.2e}")
c.check("table dI[0..5] matches simulation to 4 dp", errI <= 5.01e-5, f"sim={np.round(dI[:7], 6)}, max err={errI:.2e}")
c.check("table dI[6] = -0.00002 (to 1 sig fig, 5e-6)", abs(dI[6] - (-0.00002)) <= 5e-6, f"sim dI[6]={dI[6]:.3e}")

# Scalar recursion / closed form vs simulation
yr = [0.0, 0.0]
for t in range(Tn):
    yr.append(3 / 8 * yr[-1] - 1 / 8 * yr[-2] + 0.1)
yr = np.array(yr[2:])
c.check("scalar recursion dY[t]=3/8 dY[t-1]-1/8 dY[t-2]+dG matches simulation", np.max(np.abs(yr - dY)) < 1e-13,
        f"max diff={np.max(np.abs(yr - dY)):.1e}")
r = 1 / (2 * np.sqrt(2)); th = np.arctan2(np.sqrt(23), 3)
tt = np.arange(-1, Tn)
cf = 0.1 * (4 / 3 - r**tt * (np.cos(th * tt) / 3 - 5 / (3 * np.sqrt(23)) * np.sin(th * tt)))
c.check("closed form matches simulation for t>=0 and gives 0 at t=-1",
        np.max(np.abs(cf[1:] - dY)) < 1e-13 and abs(cf[0]) < 1e-14, f"cf(-1)={cf[0]:.1e}, max diff={np.max(np.abs(cf[1:] - dY)):.1e}")
# transfer function G->Y
H = sp.simplify((sp.Matrix([[1, 1]]) * (z * sp.eye(2) - A_sym).inv() * B_sym)[0] + 1)
c.check("G->Y transfer function is z^2/(z^2-a(1+b)z+ab)",
        sp.simplify(H - z**2 / (z**2 - a_s * (1 + b_s) * z + a_s * b_s)) == 0, f"H={sp.factor(H)}")
# dC, dI relations
dYp = np.concatenate([[0.0, 0.0], dY])
c.check("dC[t]=a dY[t-1], dI[t]=ab(dY[t-1]-dY[t-2]) hold in simulation",
        np.max(np.abs(dC - af * dYp[1:-1])) < 1e-14 and np.max(np.abs(dI - af * bf * (dYp[1:-1] - dYp[:-2]))) < 1e-14,
        "")

# Transient claims
pk = int(np.argmax(dY)); ov = dY[pk] / dYf - 1
c.check("dY jumps by dG at t=0 (75% of final change)", abs(dY[0] - 0.1) < 1e-14 and abs(dY[0] / dYf - 0.75) < 1e-12,
        f"dY[0]={dY[0]}")
c.check("dY peak 0.1391 at t=2, overshoot 4.3%", pk == 2 and abs(dY[pk] - 0.1391) < 5e-5 and abs(ov - 0.043) < 5e-4,
        f"peak t={pk}, value={dY[pk]:.5f}, overshoot={100 * ov:.3f}%")
outY = [t for t in range(Tn) if abs(dY[t] - dYf) > 0.02 * dYf]
c.check("dY within 2% of final from t=3 onward (and not at t=2)", max(outY) == 2, f"last t outside 2% band={max(outY)}")
outY_os = [t for t in range(1, Tn) if dY[t] > dYf]
c.check("only one overshoot episode for dY (dY>final only on one contiguous run of significance >0.1%)",
        sum(1 for t in range(1, Tn) if dY[t] - dYf > 1e-3 * dYf and not (dY[t - 1] - dYf > 1e-3 * dYf)) == 1,
        f"t with dY>final: {outY_os[:10]}")
pkC = int(np.argmax(dC)); ovC = dC[pkC] / (0.1 / 3) - 1
c.check("dC peaks at t=3 with ~4.3% overshoot", pkC == 3 and abs(ovC - 0.043) < 5e-4, f"peak t={pkC}, overshoot={100 * ovC:.3f}%")
outC = [t for t in range(Tn) if abs(dC[t] - 0.1 / 3) > 0.02 * 0.1 / 3]
c.check("dC within 2% from t=4 onward", max(outC) == 3, f"last t outside band={max(outC)}")
c.check("dC monotone increasing up to its peak (t=0..3)", np.all(np.diff(dC[:4]) > 0), f"{np.round(dC[:5], 5)}")
pkI = int(np.argmax(dI)); mnI = int(np.argmin(dI))
c.check("dI positive spike 0.0125 at t=1; minimum (negative) at t=4", pkI == 1 and abs(dI[1] - 0.0125) < 1e-12
        and mnI == 4 and dI[4] < 0 and dI[5] < 0, f"argmax={pkI}, argmin={mnI}, dI[4]={dI[4]:.5f}, dI[5]={dI[5]:.5f}")
c.check("decay rate r=0.3536, time constant 0.96, period 6.2, r^(period)~0.002",
        abs(r - 0.3536) < 1e-4 and abs(-1 / np.log(r) - 0.96) < 0.005 and abs(2 * np.pi / th - 6.2) < 0.05
        and abs(r ** (2 * np.pi / th) - 0.002) < 0.0006 and abs(th - 1.012) < 5e-4,
        f"tau={-1 / np.log(r):.4f}, period={2 * np.pi / th:.4f}, r^P={r ** (2 * np.pi / th):.5f}, theta={th:.5f}")
# empirical decay of error envelope
e = np.abs(dY - dYf)
# envelope = max over one oscillation-length window (7 steps); keep t<=28 so e >> machine eps * 0.13
ratio = (np.max(e[20:27]) / np.max(e[8:15])) ** (1 / 12)
c.check("empirical envelope decay rate ~ r", abs(ratio - r) < 0.05, f"empirical={ratio:.4f}, r={r:.4f}")

# Linearity / units: scaling G0 scales all deviations
x = np.array([5.0 / 3, 0.0]); Y5 = []
for t in range(10):
    Y5.append(x.sum() + 5.5); x = A @ x + Bv * 5.5
c.check("units/scaling: G0=5 gives 5x deviations", np.allclose(np.array(Y5) - 20 / 3, 5 * dY[:10], atol=1e-12), "")
# Limiting cases: b=0 -> no accelerator, I stays 0; a->0 -> C=0, Y=G immediately
Ab0 = A_sym.subs(b_s, 0)
c.check("limit b=0: eigenvalues {a,0} (pure consumption lag)", set(Ab0.eigenvals().keys()) == {a_s, 0}, f"{Ab0.eigenvals()}")
c.check("limit a=0: A nilpotent-zero, Y=G (equilibrium Y=G/(1-0))", A_sym.subs(a_s, 0).eigenvals() == {0: 2}
        and sp.simplify((G / (1 - a_s)).subs(a_s, 0) - G) == 0, "")

c.finish()
