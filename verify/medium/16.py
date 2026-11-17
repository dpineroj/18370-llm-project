"""Verify 1.16.medium: inf ||S||_inf = 6 for P=(s-1)/((s-2)(s-3)), not attained, S_n norms 6+5/n."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.optimize import minimize

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.16.medium")
s, n, w = sp.symbols("s n omega")
P = (s - 1) / ((s - 2) * (s - 3))
TARGET = 6.0

# ---------------------------------------------------------------- claimed controller and S_n (exact, symbolic n)
Cn = 5 * (6 * (n + 1) - (n - 1) * s) / (s + 6 * n + 5)
Sn_claim = (s - 2) * (s - 3) * (s + 6 * n + 5) / ((s + 2) * (s + 3) * (s + n))
S_from_C = sp.cancel(1 / (1 + P * Cn))
c.check("S = 1/(1+P C_n) equals claimed S_n (symbolic n)",
        sp.simplify(S_from_C - Sn_claim) == 0, f"S={sp.factor(S_from_C)}")
C_from_S = sp.cancel((1 - Sn_claim) / (P * Sn_claim))
c.check("C_n = (1-S_n)/(P S_n) equals claimed C_n (symbolic n)",
        sp.simplify(C_from_S - Cn) == 0, f"C={sp.factor(C_from_S)}")

# gang of four, claimed formulas
gof_claim = {
    "S": Sn_claim,
    "PS": (s - 1) * (s + 6 * n + 5) / ((s + n) * (s + 2) * (s + 3)),
    "CS": 5 * (s - 2) * (s - 3) * (6 * (n + 1) - (n - 1) * s) / ((s + n) * (s + 2) * (s + 3)),
    "T": 5 * (s - 1) * (6 * (n + 1) - (n - 1) * s) / ((s + n) * (s + 2) * (s + 3)),
}
gof_true = {"S": 1 / (1 + P * Cn), "PS": P / (1 + P * Cn), "CS": Cn / (1 + P * Cn),
            "T": P * Cn / (1 + P * Cn)}
for k in gof_true:
    c.check(f"claimed {k} formula matches recomputation", sp.simplify(gof_true[k] - gof_claim[k]) == 0, k)

# closed-loop characteristic polynomial from coprime numerators/denominators (no cancellation)
nP, dP = sp.fraction(sp.together(P))
nC, dC = sp.fraction(sp.together(Cn))
charp = sp.expand(dP * dC + nP * nC)
ratio = sp.cancel(charp / ((s + n) * (s + 2) * (s + 3)))
c.check("char poly dP dC + nP nC = const*(s+n)(s+2)(s+3)", ratio.free_symbols <= {n} and sp.diff(ratio, s) == 0,
        f"ratio={ratio}")

ns_test = [1, 2, 3, 5, 10, 37, 100, 1000]
for nv in ns_test:
    Ck = sp.cancel(Cn.subs(n, nv))
    nCk, dCk = sp.fraction(Ck)
    ch = sp.Poly(sp.expand(dP * dCk + nP * nCk), s)
    roots = [complex(r) for r in sp.Poly(ch, s).all_roots()]
    hurwitz = all(r.real < 0 for r in roots)
    # unstable pole-zero cancellation check: C zeros vs P poles (2,3), C poles vs P zero (1)
    no_bad_cancel = all(sp.simplify(nCk.subs(s, p)) != 0 for p in (2, 3)) and sp.simplify(dCk.subs(s, 1)) != 0
    proper = sp.degree(nCk, s) <= sp.degree(dCk, s)
    c.check(f"n={nv}: C_n proper, char poly Hurwitz, no RHP cancellation",
            hurwitz and no_bad_cancel and proper, f"roots={np.round(roots, 4)}")
    # GoF stable (poles via denominators) & proper
    ok = True
    for k, G in gof_true.items():
        Gk = sp.cancel(G.subs(n, nv))
        nu, de = sp.fraction(Gk)
        pr = [complex(r) for r in sp.Poly(de, s).all_roots()] if sp.degree(de, s) > 0 else []
        ok = ok and all(r.real < 0 for r in pr) and sp.degree(nu, s) <= sp.degree(de, s)
    c.check(f"n={nv}: all four Gang-of-Four TFs stable and proper", ok, "")

# ---------------------------------------------------------------- interpolation constraints exactly
c.check("S_n(1) = 1 exactly", sp.simplify(Sn_claim.subs(s, 1) - 1) == 0, str(sp.simplify(Sn_claim.subs(s, 1))))
c.check("S_n(2) = S_n(3) = 0 exactly", Sn_claim.subs(s, 2) == 0 and Sn_claim.subs(s, 3) == 0, "")
c.check("S_n(inf) = 1 exactly", sp.limit(Sn_claim.subs(n, 7), s, sp.oo) == 1, "")
B = (s - 2) * (s - 3) / ((s + 2) * (s + 3))
c.check("B(1) = 1/6 so S1(1) = 6 exactly", B.subs(s, 1) == sp.Rational(1, 6), str(B.subs(s, 1)))

# ---------------------------------------------------------------- norm of S_n: exact and dense grid
for nv in [1, 2, 5, 20, 500]:
    claim = 6 + 5 / nv
    mag2 = sp.cancel((Sn_claim * Sn_claim.subs(s, -s)).subs(n, nv).subs(s, sp.I * w))
    # exact: (6+5/n)^2 - |S|^2 >= 0 for all w, with equality at w=0
    diff = sp.factor(sp.Rational(6 * nv + 5, nv) ** 2 - mag2)
    num_d, den_d = sp.fraction(sp.together(diff))
    nump = sp.Poly(sp.expand(num_d), w)
    denp = sp.Poly(sp.expand(den_d), w)
    # positive-coefficients-in-w^2 test after substitution x=w^2
    x = sp.symbols("x")
    nx = sp.Poly(sp.expand(num_d).subs(w, sp.sqrt(x)), x)
    dx = sp.Poly(sp.expand(den_d).subs(w, sp.sqrt(x)), x)
    sgn = 1 if dx.LC() > 0 else -1
    exact_ok = all(co * sgn >= 0 for co in nx.all_coeffs()) and all(co * sgn >= 0 for co in dx.all_coeffs())
    c.check(f"n={nv}: exact |S_n(jw)| <= 6+5/n for all w (coeff-sign in w^2)", exact_ok and mag2.subs(w, 0) ==
            sp.Rational(6 * nv + 5, nv) ** 2, f"num={nx.all_coeffs()}")
    f = sp.lambdify(s, Sn_claim.subs(n, nv), "numpy")
    wg = np.concatenate([[0.0], np.logspace(-5, 6, 200000)])
    peak = np.max(np.abs(f(1j * wg)))
    c.check(f"n={nv}: grid ||S_n|| = 6+5/n", abs(peak - claim) < 1e-9 * claim, f"grid={peak:.12f} claim={claim}")
    c.check(f"n={nv}: ||S_n|| > 6 strictly", peak > TARGET, f"{peak}")

# ---------------------------------------------------------------- non-attainment: S = 6B gives improper C
S6 = 6 * B
C6 = sp.cancel((1 - S6) / (P * S6))
n6, d6 = sp.fraction(C6)
c.check("S=6B forces improper controller (deg num > deg den)", sp.degree(n6, s) > sp.degree(d6, s),
        f"C={sp.factor(C6)}")
c.check("S=6B violates S(inf)=1", sp.limit(S6, s, sp.oo) != 1, f"S6(inf)={sp.limit(S6, s, sp.oo)}")


# ---------------------------------------------------------------- lower bound: random stabilizing controllers
WG = np.concatenate([[0.0], np.logspace(-3, 4, 4000)])
pd = np.poly1d([1, -5, 6])
pn = np.poly1d([1, -1])


PD_C, PN_C = pd.coeffs, pn.coeffs
JW = 1j * WG
PD_JW = np.polyval(PD_C, JW)


def _trim(a):
    a = np.atleast_1d(np.asarray(a, dtype=float))
    nz = np.flatnonzero(a)
    return a[nz[0]:] if nz.size else np.zeros(1)


def _padd(a, b):
    n = max(len(a), len(b))
    return np.pad(a, (n - len(a), 0)) + np.pad(b, (n - len(b), 0))


def _roots(p):
    p = _trim(p)
    if len(p) < 2:
        return np.zeros(0, dtype=complex)
    comp = np.diag(np.ones(len(p) - 2), -1)
    comp[0, :] = -p[1:] / p[0]
    return np.linalg.eigvals(comp)


def stab_and_norm(num, den):
    """num/den numpy coefficient arrays of C. Return (stable, gridnorm, S(1), S(2), S(3)).

    Same logic as the original poly1d version (leading zeros trimmed, properness, Hurwitz
    closed loop, no RHP cancellation, grid norm); plain arrays only, for speed."""
    num, den = _trim(num), _trim(den)
    if len(num) > len(den):
        return False, None, None
    ch = _padd(np.convolve(PD_C, den), np.convolve(PN_C, num))
    r = _roots(ch)
    if np.any(r.real >= -1e-9):
        return False, None, None
    # no RHP cancellation
    if abs(np.polyval(num, 2)) < 1e-8 or abs(np.polyval(num, 3)) < 1e-8 or abs(np.polyval(den, 1)) < 1e-8:
        return False, None, None
    S = PD_JW * np.polyval(den, JW) / np.polyval(ch, JW)
    ch1, ch2, ch3 = np.polyval(ch, 1), np.polyval(ch, 2), np.polyval(ch, 3)
    return True, float(np.max(np.abs(S))), (np.polyval(den, 1) * np.polyval(PD_C, 1) / ch1,
                                             np.polyval(PD_C, 2) * np.polyval(den, 2) / ch2,
                                             np.polyval(PD_C, 3) * np.polyval(den, 3) / ch3)


rng = np.random.default_rng(16)
nstab, minnorm, interp_err = 0, np.inf, 0.0
pool = []  # (norm, num, den) of stabilizing samples
tries = 0
while tries < 20000:
    tries += 1
    order = rng.integers(0, 4)
    scale = 10 ** rng.uniform(-1, 3)
    num = rng.normal(size=order + 1) * scale
    den = np.concatenate([[1.0], rng.normal(size=order) * 10 ** rng.uniform(-1, 3)])
    ok, nm, iv = stab_and_norm(num, den)
    if ok:
        nstab += 1
        minnorm = min(minnorm, nm)
        interp_err = max(interp_err, abs(iv[0] - 1), abs(iv[1]), abs(iv[2]))
        pool.append((nm, num, den))
c.check("found many purely random internally stabilizing controllers", nstab >= 25, f"{nstab} of {tries}")
# second family: random perturbations of C_n (any order up to 3), stability tested directly
npert = 0
for k in range(6000):
    nv = 10 ** rng.uniform(0, 3)
    num = np.array([-5 * (nv - 1), 30 * (nv + 1)]) * (1 + 0.1 * rng.normal(size=2))
    den = np.array([1.0, 6 * nv + 5]) * np.array([1.0, 1 + 0.1 * rng.normal()])
    extra = rng.integers(0, 3)
    for _ in range(extra):  # append random extra pole/zero pairs
        num = np.polymul(num, [1.0, 10 ** rng.uniform(-2, 3) * rng.choice([-1, 1])])
        den = np.polymul(den, [1.0, 10 ** rng.uniform(-2, 3)])
    ok, nm, iv = stab_and_norm(num, den)
    if ok:
        npert += 1
        minnorm = min(minnorm, nm)
        interp_err = max(interp_err, abs(iv[0] - 1), abs(iv[1]), abs(iv[2]))
        pool.append((nm, num, den))
c.check("found many perturbed stabilizing controllers", npert >= 500, f"{npert} of 6000")
c.check("no random stabilizing controller beats 6 (grid norm is a lower bound on sup)", minnorm >= TARGET,
        f"min grid norm={minnorm:.6f} over {nstab + npert} controllers")
c.check("random stabilizing controllers satisfy S(1)=1, S(2)=S(3)=0", interp_err < 1e-6, f"maxerr={interp_err:.2e}")


# ---------------------------------------------------------------- local optimization over 2nd-order controllers
def obj(th):
    num = th[:3]
    den = np.array([1.0, th[3], th[4]])
    ok, nm, _ = stab_and_norm(num, den)
    return nm if ok else 1e6


best = np.inf
starts = 0
pool.sort(key=lambda t: t[0])
rng2 = np.random.default_rng(161)
for nm0, num0, den0 in pool[:: max(1, len(pool) // 10)][:6]:
    num0, den0 = np.atleast_1d(num0), np.atleast_1d(den0)
    while len(den0) < 3:  # pad to 2nd order with a stable common factor
        a = 10 ** rng2.uniform(-1, 2)
        num0, den0 = np.polymul(num0, [1.0, a]), np.polymul(den0, [1.0, a])
    if len(den0) > 3:
        continue
    num0 = np.concatenate([np.zeros(3 - len(num0)), num0])
    th0 = np.concatenate([num0, den0[1:]])
    if obj(th0) < 1e5:
        res = minimize(obj, th0, method="Nelder-Mead",
                       options={"maxiter": 400, "xatol": 1e-9, "fatol": 1e-11, "adaptive": True})
        best = min(best, res.fun)
        starts += 1
c.check("Nelder-Mead over 2nd-order controllers never goes below 6", starts >= 3 and best >= TARGET,
        f"best={best:.6f} ({starts} starts)")
c.check("best found controllers approach 6 (no gap above 6)", min(best, minnorm) < 6.5,
        f"best NM={best:.4f}, random min={minnorm:.4f}")

# ---------------------------------------------------------------- limiting cases
c.check("limit n->inf of ||S_n|| = 6", sp.limit(6 + 5 / n, n, sp.oo) == 6, "")
c.check("n=1 controller is 60/(s+11)", sp.simplify(Cn.subs(n, 1) - 60 / (s + 11)) == 0, str(Cn.subs(n, 1)))
c.check("units: S_n dimensionless, S_n(0)=(6n+5)/n at n=1 equals 11",
        sp.simplify(Sn_claim.subs({n: 1, s: 0})) == 11, str(Sn_claim.subs({n: 1, s: 0})))

c.finish()
