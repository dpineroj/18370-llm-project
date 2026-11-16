"""Verify 1.47.medium: in Figure 8.7, G_yd = P/(1+PC) and G_yn = 1/(1+PC)."""

import pathlib
import sys

import control as ct
import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.47.medium")

# 1. Exact symbolic solve of the full set of block equations (no hand elimination)
P, C, F, r, d, n = sp.symbols("P C F r d n")
e, u, nu, eta, y = sp.symbols("e u nu eta y")
eqs = [sp.Eq(e, F * r - y), sp.Eq(u, C * e), sp.Eq(nu, u + d), sp.Eq(eta, P * nu), sp.Eq(y, eta + n)]
sol = sp.solve(eqs, [e, u, nu, eta, y], dict=True)[0]
ysol = sp.expand(sol[y])
Gyd = sp.simplify(sp.diff(ysol, d))
Gyn = sp.simplify(sp.diff(ysol, n))
Gyr = sp.simplify(sp.diff(ysol, r))
c.check("sympy: G_yd == P/(1+PC)", sp.simplify(Gyd - P / (1 + P * C)) == 0, f"Gyd={Gyd}")
c.check("sympy: G_yn == 1/(1+PC)", sp.simplify(Gyn - 1 / (1 + P * C)) == 0, f"Gyn={Gyn}")
c.check("sympy: y linear in (r,d,n) with no constant term",
        sp.simplify(ysol.subs({r: 0, d: 0, n: 0})) == 0, f"y(0)={ysol.subs({r: 0, d: 0, n: 0})}")
c.check("consistency: G_yr == PCF/(1+PC)", sp.simplify(Gyr - P * C * F / (1 + P * C)) == 0, f"Gyr={Gyr}")

# 2. Discriminate sign: positive feedback version would give P/(1-PC) -> must differ
c.check("claimed G_yd differs from positive-feedback P/(1-PC)",
        sp.simplify(Gyd - P / (1 - P * C)) != 0, "sign of the -1 block matters")

# 3. Frequency-domain numeric: batched linear solve of the 5x5 block system on 1e5 frequencies
rng = np.random.default_rng(47)

Ptf = ct.tf([2.0, 3.0], [1.0, 0.7, 4.0, 1.0])
Ctf = ct.tf([5.0, 2.0], [1.0, 0.0])  # PI controller
w = np.logspace(-3, 3, 100000)
Pj = Ptf(1j * w)
Cj = Ctf(1j * w)
N = len(w)
# unknowns [e,u,nu,eta,y]; equations:  e + y = F r ; u - C e = 0 ; nu - u = d ; eta - P nu = 0 ; y - eta = n
M = np.zeros((N, 5, 5), dtype=complex)
M[:, 0, 0] = 1; M[:, 0, 4] = 1
M[:, 1, 1] = 1; M[:, 1, 0] = -Cj
M[:, 2, 2] = 1; M[:, 2, 1] = -1
M[:, 3, 3] = 1; M[:, 3, 2] = -Pj
M[:, 4, 4] = 1; M[:, 4, 3] = -1
rhs_d = np.zeros((N, 5, 1), dtype=complex); rhs_d[:, 2, 0] = 1
rhs_n = np.zeros((N, 5, 1), dtype=complex); rhs_n[:, 4, 0] = 1
yd = np.linalg.solve(M, rhs_d)[:, 4, 0]
yn = np.linalg.solve(M, rhs_n)[:, 4, 0]
cl_d = Pj / (1 + Pj * Cj)
cl_n = 1 / (1 + Pj * Cj)
ed = np.max(np.abs(yd - cl_d) / np.maximum(np.abs(cl_d), 1e-12))
en = np.max(np.abs(yn - cl_n) / np.maximum(np.abs(cl_n), 1e-12))
c.check("1e5-point freq sweep: G_yd matches P/(1+PC)", ed < 1e-8, f"max rel err={ed:.2e}")
c.check("1e5-point freq sweep: G_yn matches 1/(1+PC)", en < 1e-8, f"max rel err={en:.2e}")

# 4. Random complex values of P, C (300 instances, incl. edge-ish magnitudes)
errs = []
for k in range(300):
    pv = (rng.normal() + 1j * rng.normal()) * 10 ** rng.uniform(-4, 4)
    cv = (rng.normal() + 1j * rng.normal()) * 10 ** rng.uniform(-4, 4)
    if abs(1 + pv * cv) < 1e-6:
        continue

    Mk = np.array([[1, 0, 0, 0, 1], [-cv, 1, 0, 0, 0], [0, -1, 1, 0, 0], [0, 0, -pv, 1, 0], [0, 0, 0, -1, 1]], dtype=complex)
    yd_k = np.linalg.solve(Mk, [0, 0, 1, 0, 0])[4]
    yn_k = np.linalg.solve(Mk, [0, 0, 0, 0, 1])[4]
    errs.append(abs(yd_k - pv / (1 + pv * cv)) / max(abs(pv / (1 + pv * cv)), 1e-30))
    errs.append(abs(yn_k - 1 / (1 + pv * cv)) / max(abs(1 / (1 + pv * cv)), 1e-30))
c.check("300 random complex (P,C): numeric solve matches formulas", max(errs) < 1e-7, f"max rel err={max(errs):.2e}")

# 5. Time-domain simulation via python-control interconnect of the actual blocks
Pss = ct.tf2ss([1.0], [1.0, 1.0], name="P", inputs="nu", outputs="eta")
k_gain = 4.0
Css = ct.tf2ss([k_gain], [1.0], name="C", inputs="e", outputs="u")
sum_e = ct.summing_junction(inputs=["Fr", "-y"], output="e", name="sume")
sum_nu = ct.summing_junction(inputs=["u", "d"], output="nu", name="sumnu")
sum_y = ct.summing_junction(inputs=["eta", "n"], output="y", name="sumy")
sys_cl = ct.interconnect([Pss, Css, sum_e, sum_nu, sum_y], inputs=["Fr", "d", "n"], outputs=["y"])
T = np.linspace(0, 10, 4001)
resp_d = ct.forced_response(sys_cl, T, np.vstack([0 * T, np.ones_like(T), 0 * T]))
yd_sim = np.ravel(resp_d.outputs)
resp_n = ct.forced_response(sys_cl, T, np.vstack([0 * T, 0 * T, np.ones_like(T)]))
yn_sim = np.ravel(resp_n.outputs)
# analytic step responses from claimed formulas with P=1/(s+1), C=k: G_yd = 1/(s+1+k); G_yn = (s+1)/(s+1+k)
a = 1 + k_gain
yd_an = (1 - np.exp(-a * T)) / a
yn_an = 1 / a + (1 - 1 / a) * np.exp(-a * T)
c.check("interconnect sim: step d response matches P/(1+PC)",
        np.max(np.abs(yd_sim - yd_an)) < 1e-3, f"max err={np.max(np.abs(yd_sim - yd_an)):.2e}")
c.check("interconnect sim: step n response matches 1/(1+PC)",
        np.max(np.abs(yn_sim - yn_an)) < 1e-3, f"max err={np.max(np.abs(yn_sim - yn_an)):.2e}")
c.check("DC gains: y_ss(d)=1/(1+k), y_ss(n)=1/(1+k)",
        abs(yd_sim[-1] - 1 / a) < 1e-4 and abs(yn_sim[-1] - 1 / a) < 1e-4,
        f"yd_ss={yd_sim[-1]:.6f}, yn_ss={yn_sim[-1]:.6f}, 1/(1+k)={1/a:.6f}")

# 6. Limiting cases: C=0 (open loop) -> G_yd=P, G_yn=1 ; C->inf -> both -> 0
c.check("limit C=0: G_yd=P, G_yn=1", sp.simplify(Gyd.subs(C, 0) - P) == 0 and sp.simplify(Gyn.subs(C, 0) - 1) == 0,
        f"{Gyd.subs(C, 0)}, {Gyn.subs(C, 0)}")
c.check("limit C->oo: G_yd, G_yn -> 0",
        sp.limit(Gyd, C, sp.oo) == 0 and sp.limit(Gyn, C, sp.oo) == 0,
        f"{sp.limit(Gyd, C, sp.oo)}, {sp.limit(Gyn, C, sp.oo)}")

# 7. Identity / units: G_yn is dimensionless sensitivity S; G_yd = P*S
c.check("structure: G_yd == P*G_yn and G_yn + G_yr/F == 1",
        sp.simplify(Gyd - P * Gyn) == 0 and sp.simplify(Gyn + Gyr / F - 1) == 0, "S + T = 1")

# 8. Well-posedness: for 1+PC=0 the block system is singular
Msym = sp.Matrix([[1, 0, 0, 0, 1], [-C, 1, 0, 0, 0], [0, -1, 1, 0, 0], [0, 0, -P, 1, 0], [0, 0, 0, -1, 1]])
detM = sp.simplify(Msym.det())
c.check("det of block system == 1+PC (well-posedness condition)", sp.simplify(detM - (1 + P * C)) == 0, f"det={detM}")

c.finish()
