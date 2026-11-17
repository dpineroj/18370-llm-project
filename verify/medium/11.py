"""Verify 1.11.medium: 5th-order C with internal model s(s^2+4) gives phi=(s+2)^8, tracks r=t and rejects d=sin 2t."""

import pathlib
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp
from scipy import integrate
from scipy.linalg import matrix_balance

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.11.medium")
s, t = sp.symbols("s t")
rng = np.random.default_rng(1111)


def hurwitz(poly):
    """Exact strict-Hurwitz test (Routh array over the rationals)."""
    coeffs = [Fraction(int(sp.numer(a)), int(sp.denom(a))) for a in sp.Poly(poly, s).all_coeffs()]
    while coeffs and coeffs[0] == 0:
        coeffs.pop(0)
    if coeffs[0] < 0:
        coeffs = [-a for a in coeffs]
    n = len(coeffs) - 1
    if n == 0:
        return coeffs[0] != 0
    r0, r1 = coeffs[0::2], coeffs[1::2]
    w = len(r0)
    r0 = r0 + [Fraction(0)] * (w - len(r0))
    r1 = r1 + [Fraction(0)] * (w - len(r1))
    for _ in range(n):
        if r1[0] <= 0:
            return False
        new = [(r1[0] * r0[i + 1] - r0[0] * r1[i + 1]) / r1[0] for i in range(w - 1)] + [Fraction(0)]
        r0, r1 = r1, new
    return True


def tf_stable(expr):
    nn, dd = sp.fraction(sp.cancel(sp.together(expr)))
    return hurwitz(dd)


# ---------------------------------------------------------------- data (P given; C as claimed)
P = 1 / (s * (s**2 + sp.Rational(1, 5) * s + 1))
Nc = 43429 * s**5 + 73020 * s**4 + 205716 * s**3 + 172080 * s**2 + 128000 * s + 32000
Dc = sp.expand(5 * s * (s**2 + 4) * (25 * s**2 + 395 * s + 2596))
C = Nc / Dc
Np, Dp = sp.fraction(sp.cancel(P))  # Np = 5, Dp = s(5s^2+s+5)

# ---------------------------------------------------------------- properness
dn, dd = sp.degree(Nc, s), sp.degree(Dc, s)
c.check("C proper (deg num <= deg den); claimed biproper (equal degrees), order 5", dn <= dd and dn == dd == 5,
        f"deg Nc={dn}, deg Dc={dd}, C(inf)={sp.limit(C, s, sp.oo)}")

# ---------------------------------------------------------------- exact closed-loop polynomial
phi = sp.Poly(sp.expand(Dp * Dc + Np * Nc), s)
phi_monic = phi.monic()
c.check("closed-loop polynomial Dp*Dc+Np*Nc (monic) equals (s+2)^8 exactly",
        sp.expand(phi_monic.as_expr() - (s + 2) ** 8) == 0, f"phi = {sp.factor(phi.as_expr())}")
# independent numeric route: roots of numerator of 1 + P C from floating coefficients
num1, _ = sp.fraction(sp.together(1 + P * C))
rts = np.roots([float(a) for a in sp.Poly(num1, s).all_coeffs()])
c.check("numeric roots of numer(1+PC): 8 roots clustered at -2 (all Re<0)",
        len(rts) == 8 and np.all(rts.real < 0) and np.max(np.abs(rts + 2)) < 0.05,
        f"max|root+2|={np.max(np.abs(rts + 2)):.3g}, max Re={np.max(rts.real):.4f}")

# ---------------------------------------------------------------- independent pole placement (Sylvester solve)
d1, d0 = sp.symbols("d1 d0")
ns = sp.symbols("n0:6")
Dc_gen = s * (s**2 + 4) * (s**2 + d1 * s + d0)
Nc_gen = sum(ns[i] * s**i for i in range(6))
eqs = sp.Poly(sp.expand(s * (s**2 + sp.Rational(1, 5) * s + 1) * Dc_gen + Nc_gen - (s + 2) ** 8), s).all_coeffs()
sol = sp.solve(eqs, [d1, d0, *ns], dict=True)
uniq = len(sol) == 1
match = uniq and sol[0][d1] == sp.Rational(79, 5) and sol[0][d0] == sp.Rational(2596, 25) and \
    sp.expand(sum(sol[0][ns[i]] * s**i for i in range(6)) * 125 - Nc) == 0
c.check("Sylvester system with internal model s(s^2+4) has unique solution equal to the claimed C",
        match, f"solution={sol}")

# ---------------------------------------------------------------- coprimeness / no cancellations
g1 = sp.gcd(sp.Poly(Nc, s), sp.Poly(Dc, s))
g2 = sp.gcd(sp.Poly(Np * Nc, s), sp.Poly(Dp * Dc, s))
c.check("gcd(Nc, Dc) = 1 and no pole/zero cancellation in L = PC at all", g1.degree() == 0 and g2.degree() == 0,
        f"gcd(Nc,Dc)={g1.as_expr()}, gcd(NpNc,DpDc)={g2.as_expr()}")
vals = {str(z0): complex(sp.N(Nc.subs(s, z0))) for z0 in (0, 2 * sp.I, -2 * sp.I)}
plant_poles = [complex(r_) for r_ in sp.Poly(Dp, s).nroots()]
nc_at_pp = [abs(np.polyval([float(a) for a in sp.Poly(Nc, s).all_coeffs()], p_)) for p_ in plant_poles]
c.check("no imaginary-axis/unstable cancellation: Nc nonzero at 0, +/-2j and at plant poles",
        all(abs(v) > 1 for v in vals.values()) and min(nc_at_pp) > 1,
        f"Nc(0,2j,-2j)={vals}, min|Nc(plant pole)|={min(nc_at_pp):.3g}")
zc = np.roots([float(a) for a in sp.Poly(Nc, s).all_coeffs()])
pc = np.roots([float(a) for a in sp.Poly(Dc, s).all_coeffs()])
exp_z = np.array([-0.354, -0.314 + 0.746j, -0.314 - 0.746j, -0.349 + 1.746j, -0.349 - 1.746j])
exp_p = np.array([0, 2j, -2j, -7.9 + 6.437j, -7.9 - 6.437j])
okzp = all(np.min(np.abs(zc - z_)) < 2e-3 for z_ in exp_z) and all(np.min(np.abs(pc - p_)) < 2e-3 for p_ in exp_p)
c.check("controller zeros/poles match the claimed values (minimum phase)", okzp and np.all(zc.real < 0),
        f"zeros={np.round(zc, 3)}, poles={np.round(pc, 3)}")

# ---------------------------------------------------------------- gang of four
S = sp.cancel(1 / (1 + P * C))
T = sp.cancel(P * C / (1 + P * C))
PS = sp.cancel(P / (1 + P * C))
CS = sp.cancel(C / (1 + P * C))
g4 = {"S": S, "T": T, "PS": PS, "CS": CS}
stab = {k: tf_stable(v) for k, v in g4.items()}
proper = {k: sp.degree(sp.fraction(v)[0], s) <= sp.degree(sp.fraction(v)[1], s) for k, v in g4.items()}
c.check("Gang of Four all stable (exact Routh on reduced denominators) and proper", all(stab.values()) and all(proper.values()),
        f"stable={stab}, proper={proper}")
q = 25 * s**2 + 395 * s + 2596
claims = {
    "S": s**2 * (s**2 + 4) * (5 * s**2 + s + 5) * q / (125 * (s + 2) ** 8),
    "PS": s * (s**2 + 4) * q / (25 * (s + 2) ** 8),
    "CS": s * (5 * s**2 + s + 5) * Nc / (625 * (s + 2) ** 8),
    "T": Nc / (125 * (s + 2) ** 8),
}
diffs = {k: sp.cancel(sp.together(g4[k] - claims[k])) for k in claims}
c.check("claimed closed forms of S, PS, CS, T are exact", all(v == 0 for v in diffs.values()), f"diffs={diffs}")
# state-space interconnection eigenvalues (separate route)
Ap = np.array([[-0.2, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
Bp = np.array([[1.0], [0.0], [0.0]])
Cp = np.array([[0.0, 0.0, 1.0]])
dcm = sp.Poly(Dc, s).monic()
ncm = sp.Poly(Nc / sp.Poly(Dc, s).LC(), s)
qd, rem = sp.div(ncm, dcm)
Dk = float(qd.as_expr())
ac = [float(a) for a in dcm.all_coeffs()[1:]]
rc = [float(a) for a in rem.all_coeffs()]
rc = [0.0] * (5 - len(rc)) + rc
Ac = np.zeros((5, 5))
Ac[0, :] = -np.array(ac)
Ac[1:, :-1] = np.eye(4)
Bc = np.zeros((5, 1))
Bc[0, 0] = 1.0
Cc = np.array([rc])
# xp' = Ap xp + Bp(u + d), u = Cc xc + Dk e, xc' = Ac xc + Bc e, e = r - Cp xp
Acl = np.block([[Ap - Bp @ (Dk * Cp), Bp @ Cc], [-Bc @ Cp, Ac]])
ev = np.linalg.eigvals(Acl)
cp_ss = np.poly(Acl)
cp_ref = np.array([float(sp.binomial(8, k) * 2**k) for k in range(9)])
c.check("state-space closed-loop A: char poly = (s+2)^8 (rel 1e-6), eigenvalues all Re<0",
        len(ev) == 8 and np.all(ev.real < 0) and np.max(np.abs(cp_ss - cp_ref) / cp_ref) < 1e-6,
        f"max Re={np.max(ev.real):.4f} (8-fold root spreads numerically), max rel coeff err={np.max(np.abs(cp_ss - cp_ref) / cp_ref):.2g}")

# ---------------------------------------------------------------- internal-model properties
Snum = sp.Poly(sp.fraction(S)[0], s)
mult0 = 0
tmp = Snum
while tmp.eval(0) == 0:
    mult0 += 1
    tmp = sp.div(tmp, sp.Poly(s, s))[0]
c.check("S has exactly a double zero at s=0 (ramp tracking)", mult0 == 2, f"multiplicity={mult0}")
ps2 = [sp.expand(PS.subs(s, z0)) for z0 in (2 * sp.I, -2 * sp.I)]
c.check("PS vanishes at s = +/-2j (sin 2t rejection)", all(v == 0 for v in ps2), f"PS(+-2j)={ps2}")
# sanity that the test discriminates: PS of a loop lacking the s^2+4 factor would not vanish at 2j
Cbad = 1000 * (s + 0.5) ** 2 / (s * (s + 20) ** 2)
psbad = complex(sp.N(sp.cancel(P / (1 + P * Cbad)).subs(s, 2 * sp.I)))
c.check("discrimination: a controller without s^2+4 gives PS(2j) != 0", abs(psbad) > 1e-4, f"|PS_bad(2j)|={abs(psbad):.3g}")

# ---------------------------------------------------------------- error transform, FVT
R = 1 / s**2
D = 2 / (s**2 + 4)
E = sp.cancel(S * R - PS * D)
E_claim = q * (5 * s**4 + s**3 + 25 * s**2 - 6 * s + 20) / (125 * (s + 2) ** 8)
c.check("E(s) = S R - PS D equals the claimed expression", sp.cancel(sp.together(E - E_claim)) == 0,
        f"E={sp.factor(E)}")
fv = sp.limit(s * E, s, 0)
fv_r = sp.limit(s * S * R, s, 0)
fv_d = sp.limit(s * PS * D, s, 0)
c.check("final value of e (and of each component separately) is 0; E has poles only at -2",
        fv == 0 and fv_r == 0 and fv_d == 0 and hurwitz(sp.fraction(E)[1]),
        f"lim sE={fv}, ramp part={fv_r}, disturbance part={fv_d}")

# exact inverse Laplace via partial fractions at s=-2
Ep = sp.apart(E, s)
e_t = sp.Integer(0)
for term in sp.Add.make_args(Ep):
    nn, dd = sp.fraction(term)
    k = sp.degree(dd, s)
    coef = sp.simplify(nn / sp.Poly(dd, s).LC())
    e_t += coef * t ** (k - 1) / sp.factorial(k - 1) * sp.exp(-2 * t)
fe = sp.lambdify(t, e_t, "mpmath")
mp.mp.dps = 40
exact_pts = {tt: float(fe(mp.mpf(tt))) for tt in (10, 15, 20, 30)}
claimed_pts = {10: 5.4e-3, 15: 5.7e-6, 20: 2.2e-9, 30: 9e-17}
okpts = all(abs(abs(exact_pts[k]) / v - 1) < 0.06 for k, v in claimed_pts.items())
c.check("exact e(t) at t=10,15,20,30 matches claimed magnitudes (within 6%)", okpts,
        f"exact={ {k: f'{v:.3g}' for k, v in exact_pts.items()} }")

# ---------------------------------------------------------------- time simulation, r = t, d = sin 2t
# xp' = Ap xp + Bp(u + d), u = Cc xc + Dk e, xc' = Ac xc + Bc e, e = r - Cp xp  (Acl assembled above)
Br = np.concatenate([Bp[:, 0] * Dk, Bc[:, 0]])
Bd = np.concatenate([Bp[:, 0], np.zeros(5)])
# Balance the canonical realization before tight-tolerance integration. This is
# an invertible state similarity, not a transfer-function reduction.
balanced_A, transform = matrix_balance(Acl)
balanced_Br = np.linalg.solve(transform, Br)
balanced_Bd = np.linalg.solve(transform, Bd)
c.check("balanced realization retains every physical closed-loop state",
        np.allclose(Acl @ transform, transform @ balanced_A, rtol=1e-12, atol=1e-12)
        and np.linalg.matrix_rank(transform) == 8)


def rhs(tt, x):
    return balanced_A @ x + balanced_Br * tt + balanced_Bd * np.sin(2 * tt)


tgrid = np.linspace(0, 40, 10001)
simres = integrate.solve_ivp(rhs, (0, 40), np.zeros(8), t_eval=tgrid, method="RK45", rtol=1e-10, atol=1e-12)
radau = integrate.solve_ivp(rhs, (0, 40), np.zeros(8), t_eval=tgrid, method="Radau", jac=balanced_A, rtol=1e-10, atol=1e-12)
simres.y = transform @ simres.y
radau.y = transform @ radau.y
c.check("RK45 and Radau both succeed and agree on all state samples",
        simres.success and radau.success and
        np.allclose(simres.y, radau.y, rtol=1e-8, atol=1e-8))
e_sim = tgrid - (Cp @ simres.y[:3])[0]
imax = int(np.argmax(np.abs(e_sim)))
e_exact_grid = np.array([float(fe(mp.mpf(float(x)))) for x in tgrid[::50]])
agree = np.max(np.abs(e_sim[::50] - e_exact_grid))
c.check("simulation success and sim error agrees with exact inverse Laplace of E (|diff|<1e-6)",
        simres.success and agree < 1e-6, f"max diff={agree:.3g}")
c.check("simulated max|e| ~ 0.342 at t ~ 4.65", abs(np.abs(e_sim[imax]) - 0.342) < 0.005 and abs(tgrid[imax] - 4.65) < 0.1,
        f"max|e|={np.abs(e_sim[imax]):.4f} at t={tgrid[imax]:.3f}")
tail = np.max(np.abs(e_sim[tgrid >= 25]))
c.check("simulated error decays: max|e| over t in [25,40] < 1e-7, |e(10)| ~ 5.4e-3", tail < 1e-7 and
        abs(abs(e_sim[np.searchsorted(tgrid, 10)]) - 5.4e-3) < 3e-4, f"tail={tail:.3g}, e(10)={e_sim[np.searchsorted(tgrid, 10)]:.4g}")
# limiting/units case: output tracks the ramp with unit slope
uy_plant = (Cp @ simres.y[:3])[0]
c.check("output follows ramp: y(40)/40 within 1e-6 of 1 (units: y has units of r)",
        abs(uy_plant[-1] / 40 - 1) < 1e-6, f"y(40)={uy_plant[-1]:.9f}")

# ---------------------------------------------------------------- informational: is a 3rd-order IM controller ever stabilizing?
# phi3 = s^2(s^2+4)(s^2+0.2s+1) + 5*(n3 s^3+n2 s^2+n1 s+n0)/... ; random search (info only)
N = 20000
nn = rng.normal(scale=20, size=(N, 4))
base = np.array([1, 0.2, 5, 0.8, 4, 0, 0], dtype=float)
coeffs = np.tile(base, (N, 1))
coeffs[:, 3:] += nn
comp = np.zeros((N, 6, 6))
comp[:, 0, :] = -coeffs[:, 1:]
comp[:, np.arange(1, 6), np.arange(0, 5)] = 1.0
mr = np.max(np.linalg.eigvals(comp).real, axis=1)
print(f"INFO 3rd-order internal-model controllers: best max Re(pole) over {N} random draws = {mr.min():.4f}")

c.finish()
