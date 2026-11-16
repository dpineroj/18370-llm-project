"""Verify 1.61.medium: G_yr = PCF/(1+PC), dG_yr/dF = CP/(1+PC), dG_yr/dC = FP/(1+PC)^2 = G_yr S / C."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.61.medium")

# ---- 1. Derive G_yr from the Figure 11.1 loop equations by solving the linear system (not by hand)
P, C, F, r, d, nn = sp.symbols("P C F r d n")
e, u, nu, eta, y = sp.symbols("e u nu eta y")
eqs = [
    sp.Eq(e, F * r - y),
    sp.Eq(u, C * e),
    sp.Eq(nu, u + d),
    sp.Eq(eta, P * nu),
    sp.Eq(y, eta + nn),
]
solv = sp.solve(eqs, [e, u, nu, eta, y], dict=True)[0]
y_expr = sp.expand(solv[y])
Gyr = sp.simplify(sp.diff(y_expr, r))
c.check("G_yr (from solving loop eqs) == PCF/(1+PC)", sp.simplify(Gyr - P * C * F / (1 + P * C)) == 0, f"G_yr={Gyr}")
# y is linear in (r,d,n): G_yr unaffected by d, n
c.check("G_yr independent of d and n (superposition)", sp.diff(Gyr, d) == 0 and sp.diff(Gyr, nn) == 0, f"y={sp.simplify(y_expr)}")

S = 1 / (1 + P * C)
dGdF = sp.diff(Gyr, F)
dGdC = sp.diff(Gyr, C)
c.check("dG_yr/dF == CP/(1+PC) (symbolic diff of derived G_yr)", sp.simplify(dGdF - C * P / (1 + P * C)) == 0, f"dG/dF={sp.simplify(dGdF)}")
c.check("dG_yr/dC == FP/(1+PC)^2 (symbolic diff of derived G_yr)", sp.simplify(dGdC - F * P / (1 + P * C) ** 2) == 0, f"dG/dC={sp.factor(dGdC)}")
c.check("FP/(1+PC)^2 == G_yr*S/C identically", sp.simplify(F * P / (1 + P * C) ** 2 - Gyr * S / C) == 0, "")
c.check("relative sensitivities: (dG/G)/(dC/C) == S and (dG/G)/(dF/F) == 1",
        sp.simplify(dGdC * C / Gyr - S) == 0 and sp.simplify(dGdF * F / Gyr - 1) == 0, "")

# ---- 2. Numeric: finite differences on direct loop solve (numpy linear solve) at random complex points
rng = np.random.default_rng(61)


def gyr_num(Pv, Cv, Fv):
    # unknowns [e, u, nu, eta, y], r=1, d=n=0
    M = np.array([
        [1, 0, 0, 0, 1],
        [-Cv, 1, 0, 0, 0],
        [0, -1, 1, 0, 0],
        [0, 0, -Pv, 1, 0],
        [0, 0, 0, -1, 1],
    ], dtype=complex)
    b = np.array([Fv, 0, 0, 0, 0], dtype=complex)
    return np.linalg.solve(M, b)[4]


maxF = maxC = 0.0
for k in range(500):
    sc = 10.0 ** rng.uniform(-2, 2, size=3)
    Pv, Cv, Fv = (rng.normal(size=3) + 1j * rng.normal(size=3)) * sc
    if abs(1 + Pv * Cv) < 1e-2:
        continue
    h = 1e-6 * max(1.0, abs(Cv))
    hF = 1e-6 * max(1.0, abs(Fv))
    # central differences along real and imaginary directions (holomorphic check)
    dC = (gyr_num(Pv, Cv + h, Fv) - gyr_num(Pv, Cv - h, Fv)) / (2 * h)
    dCi = (gyr_num(Pv, Cv + 1j * h, Fv) - gyr_num(Pv, Cv - 1j * h, Fv)) / (2j * h)
    dF = (gyr_num(Pv, Cv, Fv + hF) - gyr_num(Pv, Cv, Fv - hF)) / (2 * hF)
    claimC = Fv * Pv / (1 + Pv * Cv) ** 2
    claimC2 = gyr_num(Pv, Cv, Fv) / (1 + Pv * Cv) / Cv
    claimF = Cv * Pv / (1 + Pv * Cv)
    sc_c = max(abs(claimC), 1e-12)
    maxC = max(maxC, abs(dC - claimC) / sc_c, abs(dCi - claimC) / sc_c, abs(claimC2 - claimC) / sc_c)
    maxF = max(maxF, abs(dF - claimF) / max(abs(claimF), 1e-12))
c.check("500 random complex (P,C,F): FD dG/dC matches FP/(1+PC)^2 and G_yr S/C", maxC < 1e-5, f"max rel err={maxC:.2e}")
c.check("500 random complex (P,C,F): FD dG/dF matches CP/(1+PC)", maxF < 1e-5, f"max rel err={maxF:.2e}")

# ---- 3. Frequency-response check with real transfer functions on a dense grid (1e5 points):
#         perturb C -> C(1+eps) and compare dG/G with S*eps; perturb F -> F(1+eps), dG/G == eps.
w = np.logspace(-3, 3, 100_000)
sj = 1j * w
Pw = 1.0 / (sj + 1) ** 2
Cw = 2.0 * (1 + 1 / (2 * sj))
Fw = 1.0 / (0.5 * sj + 1)


def G(Pv, Cv, Fv):
    return Pv * Cv * Fv / (1 + Pv * Cv)


eps = 1e-7
G0 = G(Pw, Cw, Fw)
Sw = 1 / (1 + Pw * Cw)
relC = (G(Pw, Cw * (1 + eps), Fw) - G(Pw, Cw * (1 - eps), Fw)) / (2 * eps) / G0
relF = (G(Pw, Cw, Fw * (1 + eps)) - G(Pw, Cw, Fw * (1 - eps))) / (2 * eps) / G0
errC = np.max(np.abs(relC - Sw) / np.abs(Sw))
errF = np.max(np.abs(relF - 1))
c.check("dense 1e5-pt freq grid: relative C-sensitivity of G_yr == S(jw)", errC < 1e-5, f"max rel err={errC:.2e}")
c.check("dense 1e5-pt freq grid: relative F-sensitivity of G_yr == 1", errF < 1e-5, f"max err={errF:.2e}")

# ---- 4. Limiting / special cases
# F = 1: G_yr = T and dG/dC = P S^2
c.check("special F=1: G_yr == T=PC/(1+PC) and dG/dC == P S^2",
        sp.simplify(Gyr.subs(F, 1) - P * C / (1 + P * C)) == 0 and sp.simplify(dGdC.subs(F, 1) - P * S**2) == 0, "")
# high gain C -> oo: dG/dC -> 0, dG/dF -> 1
lim1 = sp.limit(dGdC, C, sp.oo)
lim2 = sp.limit(dGdF, C, sp.oo)
c.check("limit C->oo: dG/dC -> 0 and dG/dF -> 1", lim1 == 0 and lim2 == 1, f"{lim1}, {lim2}")
# C -> 0: dG/dC -> FP (open-loop, G_yr ~ PCF)
lim3 = sp.limit(dGdC, C, 0)
c.check("limit C->0: dG/dC -> FP", sp.simplify(lim3 - F * P) == 0, f"{lim3}")
# discrimination: the non-squared denominator would be wrong
wrongC = sp.simplify(dGdC - F * P / (1 + P * C))
c.check("discrimination: FP/(1+PC) (unsquared) is NOT the C-sensitivity", wrongC != 0, f"diff={wrongC}")

# ---- 5. Units: G_yr, dG/dF dimensionless ratio; dG/dC has units of G_yr/C, i.e. scaling C by k, P by 1/k
#         leaves G_yr unchanged and multiplies dG/dC by 1/k.
kk = sp.symbols("k", positive=True)
c.check("unit scaling C->kC, P->P/k: G_yr invariant, dG/dC scales by 1/k",
        sp.simplify(Gyr.subs({C: kk * C, P: P / kk}, simultaneous=True) - Gyr) == 0
        and sp.simplify(dGdC.subs({C: kk * C, P: P / kk}, simultaneous=True) - dGdC / kk) == 0, "")

c.finish()
