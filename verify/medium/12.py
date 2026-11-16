"""Verify 1.12.medium: C(s)=(139s-59)/(s-10) internally stabilizes P=s/((s-1)(10s+1)), CL poles -1 (x3), Gyd(0)=0."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.12.medium")
s = sp.symbols("s")

# Plant and claimed controller (from the problem / the claim only)
nP, dP = s, sp.expand((s - 1) * (10 * s + 1))
nC, dC = 139 * s - 59, s - 10
P = nP / dP
C = nC / dC

# ---------------- properness ----------------
degn, degd = sp.degree(nC, s), sp.degree(dC, s)
c.check("C is proper (deg num <= deg den)", degn <= degd, f"deg nC={degn}, deg dC={degd}")
limC = sp.limit(C, s, sp.oo)
c.check("C(inf) finite", limC.is_finite, f"C(inf)={limC}")

# ---------------- coprimeness / cancellations ----------------
gP = sp.gcd(nP, dP)
gC = sp.gcd(sp.Poly(nC, s), sp.Poly(dC, s))
c.check("nP,dP coprime", sp.degree(gP, s) == 0, f"gcd={gP}")
c.check("nC,dC coprime", gC.degree() == 0, f"gcd={gC}")
L = sp.cancel(P * C)
Ln, Ld = sp.fraction(sp.factor(L))
deg_loop = sp.degree(sp.expand(Ld), s)
c.check("no pole-zero cancellation in L=PC (deg den L = deg dP + deg dC)",
        deg_loop == sp.degree(dP, s) + sp.degree(dC, s), f"L={sp.factor(L)}")
# explicit: controller pole vs plant zeros, controller zeros vs plant poles
c.check("controller pole 10 is not a plant zero", sp.simplify(nP.subs(s, 10)) != 0, f"nP(10)={nP.subs(s, 10)}")
zc = sp.solve(nC, s)
c.check("controller zero is not a plant pole", all(sp.simplify(dP.subs(s, z)) != 0 for z in zc),
        f"zeros of C={zc}, dP at them={[dP.subs(s, z) for z in zc]}")

# ---------------- characteristic polynomial ----------------
phi = sp.expand(dP * dC + nP * nC)
c.check("phi = dP dC + nP nC equals 10(s+1)^3 exactly",
        sp.expand(phi - 10 * (s + 1) ** 3) == 0, f"phi={sp.factor(phi)}")
roots = sp.roots(sp.Poly(phi, s))
c.check("closed-loop poles are exactly {-1: multiplicity 3}", roots == {-1: 3}, f"roots={roots}")
# Routh-Hurwitz independently on the raw coefficients
a3, a2, a1, a0 = [sp.Poly(phi, s).coeff_monomial(s ** k) for k in (3, 2, 1, 0)]
rh = all(x > 0 for x in (a3, a2, a1, a0)) and (a2 * a1 - a3 * a0) > 0
c.check("Routh-Hurwitz on phi coefficients", rh, f"coeffs={a3},{a2},{a1},{a0}, a2a1-a3a0={a2*a1-a3*a0}")

# ---------------- Gang of Four ----------------
gof = {
    "S=1/(1+PC)": 1 / (1 + P * C),
    "PS=P/(1+PC)": P / (1 + P * C),
    "CS=C/(1+PC)": C / (1 + P * C),
    "T=PC/(1+PC)": P * C / (1 + P * C),
}
claimed_gof = {
    "S=1/(1+PC)": (s - 1) * (10 * s + 1) * (s - 10) / (10 * (s + 1) ** 3),
    "PS=P/(1+PC)": s * (s - 10) / (10 * (s + 1) ** 3),
    "CS=C/(1+PC)": (s - 1) * (10 * s + 1) * (139 * s - 59) / (10 * (s + 1) ** 3),
    "T=PC/(1+PC)": s * (139 * s - 59) / (10 * (s + 1) ** 3),
}
for name, G in gof.items():
    Gc = sp.cancel(sp.together(G))
    n, d = sp.fraction(Gc)
    poles = sp.roots(sp.Poly(d, s))
    proper = sp.degree(n, s) <= sp.degree(d, s)
    stable = all(sp.re(p) < 0 for p in poles)
    c.check(f"GoF {name} proper and stable", proper and stable, f"{sp.factor(Gc)}; poles={poles}")
    c.check(f"GoF {name} matches claimed expression", sp.simplify(Gc - claimed_gof[name]) == 0, "")

# Dense frequency grid: GoF magnitudes finite & bounded (H-inf), and match numerically
w = np.logspace(-4, 4, 200001)
jw = 1j * w
Pn = jw / ((jw - 1) * (10 * jw + 1))
Cn = (139 * jw - 59) / (jw - 10)
Sn = 1 / (1 + Pn * Cn)
peaks = [np.max(np.abs(x)) for x in (Sn, Pn * Sn, Cn * Sn, Pn * Cn * Sn)]
c.check("GoF H-inf norms finite on 2e5-point grid", all(np.isfinite(peaks)) and max(peaks) < 1e4,
        f"peaks={[f'{p:.3g}' for p in peaks]}")

# Nyquist cross-check: L has 2 open-loop RHP poles (1 and 10); need 2 CCW encirclements of -1
wn = np.concatenate([-w[::-1], w])
Lw = ((1j * wn) / ((1j * wn - 1) * (10j * wn + 1))) * ((139j * wn - 59) / (1j * wn - 10))
ang = np.unwrap(np.angle(Lw + 1))
enc = (ang[-1] - ang[0]) / (2 * np.pi)  # L(inf)=0 so closing arc adds nothing
c.check("Nyquist: net CCW encirclements of -1 equal # RHP open-loop poles (2)", abs(enc - 2) < 0.05, f"enc={enc:.4f}")

# ---------------- DC gain ----------------
Gyd = sp.cancel(P / (1 + P * C))
dc = Gyd.subs(s, 0)
c.check("DC gain Gyd(0) = 0 (exact)", dc == 0, f"Gyd(0)={dc}")

# ---------------- simulation of the interconnection (independent realizations) ----------------
# P: x1 = y-chain. Controllable canonical form of s/(10s^2-9s-1) = 0.1 s/(s^2-0.9s-0.1)
Ap = np.array([[0.0, 1.0], [0.1, 0.9]])
Bp = np.array([[0.0], [1.0]])
Cp = np.array([[0.0, 0.1]])
# C: (139s-59)/(s-10) = 139 + (139*10-59)/(s-10) = 139 + 1331/(s-10)
Ac, Bc, Cc, Dc = np.array([[10.0]]), np.array([[1.0]]), np.array([[1331.0]]), np.array([[139.0]])
# Check realizations against transfer functions at a test point
s0 = 0.37 + 1.3j
Pr = (Cp @ np.linalg.solve(s0 * np.eye(2) - Ap, Bp))[0, 0]
Cr = (Cc @ np.linalg.solve(s0 * np.eye(1) - Ac, Bc) + Dc)[0, 0]
c.check("state-space realizations reproduce P and C", abs(Pr - complex(P.subs(s, s0))) < 1e-12 and
        abs(Cr - complex(C.subs(s, s0))) < 1e-12, f"|dP|={abs(Pr-complex(P.subs(s,s0))):.1e}")
# Closed loop: u = Cc xc + Dc (r - y), xc' = Ac xc + Bc (r - y), xp' = Ap xp + Bp (u + d), y = Cp xp
Acl = np.block([[Ap - Bp @ Dc @ Cp, Bp @ Cc], [-Bc @ Cp, Ac]])
Bcl = np.block([[Bp @ Dc, Bp], [Bc, np.zeros((1, 1))]])  # inputs [r, d]
# exact charpoly of the realization (independent of Diophantine algebra)
Acl_sym = sp.Matrix([[sp.nsimplify(v, rational=True) for v in row] for row in Acl.tolist()])
cp = sp.expand(Acl_sym.charpoly(s).as_expr())
c.check("charpoly of closed-loop state matrix = (s+1)^3", sp.expand(cp - (s + 1) ** 3) == 0, f"charpoly={sp.factor(cp)}")
eig = np.linalg.eigvals(Acl)
c.check("numerical eig(Acl) all in LHP near -1", np.all(eig.real < 0) and np.max(np.abs(eig + 1)) < 1e-3,
        f"eig={np.round(eig, 5)}")


def sim(r, d, x0, T=40.0):
    f = lambda t, x: Acl @ x + Bcl @ np.array([r, d])
    sol = solve_ivp(f, (0, T), x0, rtol=1e-10, atol=1e-12, dense_output=True)
    tt = np.linspace(0, T, 4001)
    X = sol.sol(tt)
    y = (Cp @ X[:2]).ravel()
    u = (Cc @ X[2:] + Dc @ (r - Cp @ X[:2])).ravel()
    return tt, X, y, u


tt, X, y, u = sim(0.0, 1.0, np.zeros(3))
c.check("sim: unit step in d -> y(T) ~ 0 (DC gain 0)", abs(y[-1]) < 1e-6, f"y(40)={y[-1]:.2e}, max|y|={np.max(abs(y)):.3f}")
# final value of u for step d: CS? u = -C y... u -> -T(0)*1? Gud = -PC/(1+PC) => T(0)=0 -> u(inf)=0... check with formula-free number
Gud0 = sp.cancel(-P * C / (1 + P * C)).subs(s, 0)
c.check("sim: u(T) matches -T(0) for step d", abs(u[-1] - float(Gud0)) < 1e-6, f"u(40)={u[-1]:.2e}, -T(0)={Gud0}")
# Compare sim with analytic inverse Laplace of Gyd/s
t = sp.symbols("t", positive=True)
yd = sp.inverse_laplace_transform(sp.apart(Gyd / s, s), s, t)
yd_f = sp.lambdify(t, yd, "numpy")
err = np.max(np.abs(y[1:] - yd_f(tt[1:])))
c.check("sim y(t) matches inverse Laplace of Gyd(s)/s", err < 1e-6, f"max err={err:.2e}")
tt, X, y, u = sim(1.0, 0.0, np.zeros(3))
c.check("sim: step in r -> bounded, settles (T(0)=0)", abs(y[-1]) < 1e-6 and np.all(np.isfinite(X)), f"y(40)={y[-1]:.2e}")
rng = np.random.default_rng(12)
ok_ic = True
worst = 0.0
for _ in range(20):
    x0 = rng.normal(size=3) * 10
    _, X, _, _ = sim(0.0, 0.0, x0)
    worst = max(worst, np.max(np.abs(X[:, -1])))
    ok_ic &= np.max(np.abs(X[:, -1])) < 1e-6 * np.max(np.abs(x0))
c.check("sim: 20 random initial states (incl. unstable controller state) decay to 0", ok_ic, f"worst |x(40)|={worst:.2e}")

# ---------------- limiting / special cases ----------------
k = sp.symbols("k", real=True)
phik = sp.expand(dP + nP * k)
c.check("special case: static gain C=k never stabilizes (constant term -1 for all k)",
        sp.Poly(phik, s).coeff_monomial(1) == -1, f"phi_k={phik}")
# sweep static k numerically
bad = [kk for kk in np.linspace(-1000, 1000, 2001) if np.all(np.roots([10, kk - 9, -1]).real < 0)]
c.check("sweep k in [-1000,1000]: no stabilizing static gain", len(bad) == 0, f"#stabilizing={len(bad)}")
# integrator in C forces phi(0)=0
phi_int = sp.expand(dP * s * (s + 5) + nP * (s ** 2 + 3 * s + 2))
c.check("special case: integrator in C gives phi(0)=0 (hidden pole at 0)", phi_int.subs(s, 0) == 0, "")
# batched Hurwitz test: eigenvalues of stacked companion matrices (independent of Routh algebra)
def hurwitz_batch(coeffs):
    coeffs = np.asarray(coeffs, float)
    n = coeffs.shape[1] - 1
    mon = coeffs[:, 1:] / coeffs[:, :1]
    comp = np.zeros((coeffs.shape[0], n, n))
    comp[:, 0, :] = -mon
    comp[:, 1:, :-1] += np.eye(n - 1)
    return np.all(np.linalg.eigvals(comp).real < 0, axis=1)


def pmul(a, b):  # batched polynomial multiply, rows = instances
    out = np.zeros((a.shape[0], a.shape[1] + b.shape[1] - 1))
    for i in range(a.shape[1]):
        for j in range(b.shape[1]):
            out[:, i + j] += a[:, i] * b[:, j]
    return out


def padd(a, b):
    n = max(a.shape[1], b.shape[1])
    A = np.zeros((a.shape[0], n)); A[:, n - a.shape[1]:] = a
    B = np.zeros((b.shape[0], n)); B[:, n - b.shape[1]:] = b
    return A + B


N = 20000
dPv = np.tile([10.0, -9.0, -1.0], (N, 1))
nPv = np.tile([1.0, 0.0], (N, 1))
# stable first-order controllers: random search, none should stabilize (parity interlacing)
a0 = rng.uniform(0.01, 100, N)  # stable controller pole at -a0
num1 = rng.uniform(-500, 500, (N, 2))
ph1 = padd(pmul(dPv, np.column_stack([np.ones(N), a0])), pmul(nPv, num1))
found = int(np.sum(hurwitz_batch(ph1)))
# sanity that the batch tester works: the claimed design must test Hurwitz
claim_ok = bool(hurwitz_batch(padd(pmul(dPv[:1], np.array([[1.0, -10.0]])), pmul(nPv[:1], np.array([[139.0, -59.0]]))))[0])
c.check("20000 random stable 1st-order C: none stabilizes (PIP claim); batch tester accepts claimed C",
        found == 0 and claim_ok, f"found={found}, claimed design Hurwitz={claim_ok}")
# "Gyd(0)=0 for any internally stabilizing design": random 2nd-order controllers that stabilize
N2 = 40000
dcp = np.column_stack([np.ones(N2), rng.uniform(-30, 30, (N2, 2))])
ncp = rng.uniform(-300, 300, (N2, 3))
ph2 = padd(pmul(np.tile([10.0, -9.0, -1.0], (N2, 1)), dcp), pmul(np.tile([1.0, 0.0], (N2, 1)), ncp))
stab = hurwitz_batch(ph2)
cnt = int(stab.sum())
se = 1e-9
Pv = se / ((se - 1) * (10 * se + 1))
Cv = (ncp[:, 0] * se ** 2 + ncp[:, 1] * se + ncp[:, 2]) / (dcp[:, 0] * se ** 2 + dcp[:, 1] * se + dcp[:, 2])
dc_bad = int(np.sum(np.abs(Pv / (1 + Pv * Cv))[stab] > 1e-6))
c.check("random stabilizing 2nd-order C: Gyd(0)=0 in all (found >= 1 instance)", cnt > 0 and dc_bad == 0,
        f"stabilizing found={cnt}, nonzero DC={dc_bad}")

# units/dimension sanity: time scaling s -> s/alpha scales poles by alpha; check pole of phi under rescaling
alpha = sp.Rational(3)
phi_scaled = sp.expand(phi.subs(s, s / alpha) * alpha ** 3)
c.check("dimension sanity: time scaling by 3 moves triple pole to -3", sp.roots(sp.Poly(phi_scaled, s)) == {-3: 3}, "")

c.finish()
