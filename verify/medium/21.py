"""Verify 1.21.medium: tau=w0 t, z1=q, z2=qdot/w0, v=F/k gives z1'=z2, z2'=-z1-2 zeta z2+v; Q=1/(2zeta)=sqrt(km)/c."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.21.medium")

m, cc, k = sp.symbols("m c k", positive=True)
t, tau = sp.symbols("t tau", positive=True)
w0 = sp.sqrt(k / m)
zeta = cc / (2 * sp.sqrt(k * m))

# ---- (a) exact: (q'' + 2 zeta w0 q' + w0^2 q - w0^2 F/k) * m == m q'' + c q' + k q - F, for symbolic q-derivs
q0, q1, q2, F = sp.symbols("q0 q1 q2 F")
lhs_norm = q2 + 2 * zeta * w0 * q1 + w0**2 * q0 - w0**2 * (F / k)
lhs_orig = m * q2 + cc * q1 + k * q0 - F
c.check("(a) m*(normalized eq) == original eq identically (so they share solutions since m>0)",
        sp.simplify(m * lhs_norm - lhs_orig) == 0, f"diff={sp.simplify(m * lhs_norm - lhs_orig)}")

# ---- (b) exact chain-rule check with an arbitrary function Z(tau): q(t) = Z(w0 t)
Z = sp.Function("Z")
V = sp.Function("V")
qt = Z(w0 * t)
# if the normalized eqs hold, Z'' = -Z - 2 zeta Z' + V(tau). Plug q into original with F(t) = k*V(w0 t)
orig_res = m * sp.diff(qt, t, 2) + cc * sp.diff(qt, t) + k * qt - k * V(w0 * t)
taus = sp.Symbol("s_", positive=True)
orig_res = orig_res.subs(w0 * t, taus).doit()
Zp, Zpp = sp.symbols("Zp Zpp")
orig_res = orig_res.subs(sp.Derivative(Z(taus), (taus, 2)), Zpp).subs(sp.Derivative(Z(taus), taus), Zp)
orig_res = sp.simplify(orig_res)
norm_rhs = -Z(taus) - 2 * zeta * Zp + V(taus)
c.check("(b) substituting q(t)=z1(w0 t), F=k v: original eq == k*(z1''+2 zeta z1'+z1-v) exactly",
        sp.simplify(orig_res - k * (Zpp - norm_rhs)) == 0, f"orig_res={orig_res}")
xx = sp.Symbol("xx")
z2_expr = sp.Subs(sp.Derivative(Z(xx), xx), xx, w0 * t)  # dZ/dtau evaluated at tau = w0 t
chain = sp.simplify(sp.diff(qt, t) / w0 - z2_expr)
c.check("(b) z2 = dq/dtau equals qdot/w0 (chain rule, symbolic)", chain == 0, f"qdot/w0 - dZ/dtau = {chain}")

# ---- Q relation
c.check("Q = 1/(2 zeta) == sqrt(k m)/c",
        sp.simplify(1 / (2 * zeta) - sp.sqrt(k * m) / cc) == 0, f"1/(2zeta)={sp.simplify(1/(2*zeta))}")

# ---- Numerical: random m,c,k,F(t), IC; simulate original in t and normalized in tau; compare
rng = np.random.default_rng(2121)
max_e1 = max_e2 = 0.0
for trial in range(60):
    mv = 10 ** rng.uniform(-1, 1)
    cv = 10 ** rng.uniform(-2, 1)
    kv = 10 ** rng.uniform(-1, 1.3)
    if trial < 5:
        cv = 2 * np.sqrt(kv * mv)  # critical damping
    a1, f1, a2, f2 = rng.normal(), rng.uniform(0.1, 3), rng.normal(), rng.uniform(0.1, 3)

    def Ff(tt, a1=a1, f1=f1, a2=a2, f2=f2):
        return a1 * np.sin(f1 * tt) + a2 * np.cos(f2 * tt) + 0.3

    w0v = np.sqrt(kv / mv)
    zv = cv / (2 * np.sqrt(kv * mv))
    qi, vi = rng.normal(), rng.normal()
    Tend = 8.0 / w0v * min(w0v, 3.0)  # bounded physical horizon
    T = np.linspace(0, Tend, 300)
    so = solve_ivp(lambda tt, x: [x[1], (Ff(tt) - cv * x[1] - kv * x[0]) / mv], (0, Tend), [qi, vi],
                   t_eval=T, rtol=1e-10, atol=1e-12)
    sn = solve_ivp(lambda ta, z: [z[1], -z[0] - 2 * zv * z[1] + Ff(ta / w0v) / kv],
                   (0, w0v * Tend), [qi, vi / w0v], t_eval=w0v * T, rtol=1e-10, atol=1e-12)
    sc1 = 1 + np.max(np.abs(so.y[0]))
    sc2 = 1 + np.max(np.abs(so.y[1]))
    max_e1 = max(max_e1, np.max(np.abs(so.y[0] - sn.y[0])) / sc1)
    max_e2 = max(max_e2, np.max(np.abs(so.y[1] - w0v * sn.y[1])) / sc2)
c.check("60 random (m,c,k,F,IC): q(t) == z1(w0 t) from normalized sim", max_e1 < 1e-6, f"max rel err={max_e1:.2e}")
c.check("60 random: qdot(t) == w0 * z2(w0 t)", max_e2 < 1e-6, f"max rel err={max_e2:.2e}")

# ---- Discrimination: using z2 = qdot (no 1/w0) or v = F/m should break agreement when w0 != 1
mv, cv, kv = 1.0, 0.4, 4.0
w0v, zv = np.sqrt(kv / mv), cv / (2 * np.sqrt(kv * mv))
T = np.linspace(0, 5, 200)
so = solve_ivp(lambda tt, x: [x[1], (1.0 - cv * x[1] - kv * x[0]) / mv], (0, 5), [0, 0], t_eval=T, rtol=1e-10)
bad = solve_ivp(lambda ta, z: [z[1], -z[0] - 2 * zv * z[1] + 1.0 / mv], (0, w0v * 5), [0, 0],
                t_eval=w0v * T, rtol=1e-10)
c.check("mutation: v=F/m instead of F/k gives mismatch (sim test is discriminating)",
        np.max(np.abs(so.y[0] - bad.y[0])) > 1e-2, f"err={np.max(np.abs(so.y[0]-bad.y[0])):.3f}")

# ---- Limiting cases
# zeta=0 (c=0): normalized system undamped with natural frequency exactly 1 in tau
Anorm = lambda z: np.array([[0, 1], [-1, -2 * z]])  # noqa: E731
ev0 = np.linalg.eigvals(Anorm(0.0))
c.check("limit c=0: zeta=0, eigenvalues of normalized system are +/- j (unit frequency in tau)",
        np.allclose(sorted(ev0.imag), [-1, 1]) and np.allclose(ev0.real, 0), f"eig={ev0}")
evc = np.linalg.eigvals(Anorm(1.0))
c.check("limit zeta=1 (c=2 sqrt(km)): double eigenvalue -1 (critical damping)",
        np.allclose(evc, [-1, -1], atol=1e-6), f"eig={evc}")
# static gain: DC steady state z1 = v, i.e. q = F/k
mv, cv, kv, Fc = 2.0, 3.0, 5.0, 1.7
zv = cv / (2 * np.sqrt(kv * mv))
zeq = np.linalg.solve(Anorm(zv), -np.array([0.0, Fc / kv]))  # normalized equilibrium with v=F/k
sso = solve_ivp(lambda tt, x: [x[1], (Fc - cv * x[1] - kv * x[0]) / mv], (0, 40), [0, 0], rtol=1e-10, atol=1e-12)
c.check("static limit: normalized equilibrium z1 equals simulated steady state q(inf)=F/k of the original",
        abs(zeq[0] - sso.y[0, -1]) < 1e-6 and abs(zeq[1]) < 1e-12,
        f"z1_eq={zeq[0]:.6f}, q(40)={sso.y[0, -1]:.6f}, F/k={Fc / kv}")

# ---- Units / invariance: zeta, u dimensionless/consistent. Scaling mass, damping, stiffness, force
# by (L^2 M, L M, M, M) style: m->a m, c->a c, k->a k, F->a F leaves zeta,u unchanged; m->b^2 m, c->b c leaves zeta.
a_, b_ = sp.symbols("alpha beta", positive=True)
z_s1 = zeta.subs({m: a_ * m, cc: a_ * cc, k: a_ * k}, simultaneous=True)
z_s2 = zeta.subs({m: b_**2 * m, cc: b_ * cc}, simultaneous=True)
w_s2 = w0.subs({m: b_**2 * m}, simultaneous=True)
c.check("dimension check: zeta invariant under common scaling and under time rescaling; w0 scales as 1/beta",
        sp.simplify(z_s1 - zeta) == 0 and sp.simplify(z_s2 - zeta) == 0 and sp.simplify(w_s2 - w0 / b_) == 0,
        f"{sp.simplify(z_s1)}, {sp.simplify(z_s2)}, {sp.simplify(w_s2)}")

c.finish()
