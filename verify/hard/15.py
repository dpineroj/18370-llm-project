"""Verify 1.15.hard: Youla set C=(Y+MQ)/(X-NQ), Q in RH_inf (well-posed); step tracking iff M(0)[X(0)-N(0)Q(0)]=0."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import signal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.15.hard")
rng = np.random.default_rng(1515)

pm, pa, pv = np.polymul, np.polyadd, np.polyval


def trim(p, tol=1e-10):
    p = np.atleast_1d(np.asarray(p, dtype=float))
    scale = max(np.max(np.abs(p)), 1e-300)
    k = 0
    while k < len(p) - 1 and abs(p[k]) <= tol * scale:
        k += 1
    return p[k:]


def neg(p):
    return -np.asarray(p, dtype=float)


def hurwitz(p, margin=1e-7):
    r = np.roots(trim(p))
    return (len(r) == 0 or np.max(r.real) < -margin), (np.max(r.real) if len(r) else -np.inf)


def roots_poly(rts):
    return np.real(np.poly(rts))


def dioph(a, b, acl, n):
    """Solve a*x + b*y = acl, deg x = deg y = n-1 (Sylvester system, independent of the claim)."""
    a = np.concatenate([np.zeros(n + 1 - len(a)), a])
    b = np.concatenate([np.zeros(n + 1 - len(b)), b])
    cols = []
    for poly in (a, b):
        for k in range(n):
            e = np.zeros(n)
            e[k] = 1.0
            cols.append(np.convolve(poly, e))
    A = np.column_stack(cols)
    sol = np.linalg.solve(A, acl)
    return sol[:n], sol[n:]


def rand_stable_roots(k, lo=0.3, hi=4.0):
    out = []
    while len(out) < k:
        if k - len(out) >= 2 and rng.random() < 0.4:
            re, im = -rng.uniform(lo, hi), rng.uniform(0.2, 3.0)
            out += [complex(re, im), complex(re, -im)]
        else:
            out.append(-rng.uniform(lo, hi))
    return out


def random_plant(n, biproper=False, kind="neither"):
    """Random b/a with some unstable poles; kind in neither / zero0 / pole0."""
    while True:
        prt = [rng.uniform(-3, 3) for _ in range(n)]
        if rng.random() < 0.5:
            prt[0] = rng.uniform(0.2, 2.5)  # make sure there is an unstable pole
        m = n if biproper else int(rng.integers(0, n))
        zrt = [rng.uniform(-3, 3) for _ in range(m)]
        if kind == "zero0" and m >= 1:
            zrt[0] = 0.0
        if kind == "pole0":
            prt[0] = 0.0
        if kind == "neither":
            if min(abs(np.array(prt + zrt + [1.0]))) < 0.1:
                continue
        elif kind == "zero0" and m == 0:
            continue
        # coprimeness margin
        if m and n and np.min(np.abs(np.subtract.outer(prt, zrt))) < 0.2:
            continue
        a = rng.uniform(0.5, 2.0) * roots_poly(prt)
        b = rng.choice([-1, 1]) * rng.uniform(0.5, 3.0) * (roots_poly(zrt) if m else np.array([1.0]))
        return a, b


def build_factors(a, b):
    n = len(a) - 1
    L = roots_poly(-rng.uniform(0.5, 3.0, n))  # distinct stable roots
    acl = roots_poly(rand_stable_roots(2 * n - 1)) * rng.uniform(0.5, 2.0)
    x0, y0 = dioph(a, b, acl, n)
    return dict(a=a, b=b, L=L, acl=acl, x0=x0, y0=y0, n=n)


def rand_Q():
    k = int(rng.integers(0, 3))
    qd = roots_poly(rand_stable_roots(k)) if k else np.array([1.0])
    qn = rng.normal(size=int(rng.integers(1, k + 2))) * rng.uniform(0.2, 3.0)
    return qn, qd


def youla_C(F, qn, qd):
    a, b, L, acl, x0, y0 = F["a"], F["b"], F["L"], F["acl"], F["x0"], F["y0"]
    L2 = pm(L, L)
    Cn = pa(pm(pm(y0, L2), qd), pm(pm(a, qn), acl))
    Cd = pa(pm(pm(x0, L2), qd), neg(pm(pm(b, qn), acl)))
    return Cn, Cd


def ev(F, s, qn, qd):
    """Evaluate M,N,X,Y,Q at points s from their definitions."""
    a, b, L, acl, x0, y0 = F["a"], F["b"], F["L"], F["acl"], F["x0"], F["y0"]
    Lv = pv(L, s)
    M = pv(a, s) / Lv
    N = pv(b, s) / Lv
    X = pv(x0, s) * Lv / pv(acl, s)
    Y = pv(y0, s) * Lv / pv(acl, s)
    Q = pv(qn, s) / pv(qd, s)
    return M, N, X, Y, Q


w_dense = np.concatenate([[0.0], np.logspace(-4, 4, 100_000)])
s_dense = 1j * w_dense

# ---------------------------------------------------------------- 1. sufficiency
n_inst, n_stab, n_bez, n_g4, worst_g4, worst_bez, n_prop = 0, 0, 0, 0, 0.0, 0.0, 0
w_small = 1j * np.concatenate([[0.0], np.logspace(-3, 3, 400)])
while n_inst < 300:
    n = int(rng.integers(1, 4))
    a, b = random_plant(n, biproper=rng.random() < 0.3)
    F = build_factors(a, b)
    if abs(F["x0"][0]) < 1e-2:
        continue
    qn, qd = rand_Q()
    Cn, Cd = youla_C(F, qn, qd)
    Cn_t, Cd_t = trim(Cn), trim(Cd)
    if len(Cn_t) > len(Cd_t):  # improper (V(inf)=0) -- excluded by the claim
        continue
    n_inst += 1
    n_prop += 1
    chi = pa(pm(a, Cd), pm(b, Cn))  # independent closed-loop characteristic polynomial
    ok, _ = hurwitz(chi)
    n_stab += ok
    s = w_small
    M, N, X, Y, Q = ev(F, s, qn, qd)
    worst_bez = max(worst_bez, np.max(np.abs(M * X + N * Y - 1)))
    Pv = pv(b, s) / pv(a, s)
    Cv = pv(Cn, s) / pv(Cd, s)
    S = 1 / (1 + Pv * Cv)
    U, V = Y + M * Q, X - N * Q
    errs = [S - M * V, Pv * S - N * V, Cv * S - M * U, Pv * Cv * S - N * U, M * V + N * U - 1]
    e = max(np.max(np.abs(x)) / (1 + np.max(np.abs(S))) for x in errs)
    worst_g4 = max(worst_g4, e)
    n_g4 += e < 1e-6
c.check("Bezout MX+NY=1 holds for constructed factors", worst_bez < 1e-8, f"max|MX+NY-1|={worst_bez:.2e}")
c.check("Youla C internally stabilizes (char poly a*Cd+b*Cn Hurwitz) for 300 random (P,Q)",
        n_stab == n_inst, f"{n_stab}/{n_inst} stable")
c.check("S=MV, PS=NV, CS=MU, T=NU, MV+NU=1 on grid (direct 1/(1+PC))", n_g4 == n_inst,
        f"{n_g4}/{n_inst}, worst rel err={worst_g4:.2e}")

# dense-grid check on one instance (1e5 points)
a, b = np.array([1.0, 1.0, -2.0]), np.array([1.0, 3.0])  # (s+2)(s-1), zero at -3
F = build_factors(a, b)
qn, qd = np.array([2.0, -1.0]), np.array([1.0, 3.0, 4.0])
Cn, Cd = youla_C(F, qn, qd)
M, N, X, Y, Q = ev(F, s_dense, qn, qd)
Pv = pv(b, s_dense) / pv(a, s_dense)
Cv = pv(Cn, s_dense) / pv(Cd, s_dense)
S = 1 / (1 + Pv * Cv)
g4 = [S, Pv * S, Cv * S, Pv * Cv * S]
sup = [np.max(np.abs(x)) for x in g4]
dev = np.max(np.abs(S - M * (X - N * Q)))
c.check("dense 1e5-point grid: gang of four bounded and S=MV", max(sup) < 1e4 and dev < 1e-8,
        f"sup|GoF|={[f'{v:.3g}' for v in sup]}, max|S-MV|={dev:.1e}")

# ---------------------------------------------------------------- 2. completeness
def stabilizers_by_search(a, b, count):
    """Find stabilizing C=k(s+z)/(s+p) (or 2nd order) by brute random search, not from Youla."""
    found = []
    tries = 0
    while len(found) < count and tries < 20000:
        tries += 1
        order = int(rng.integers(1, 3))
        k = rng.choice([-1, 1]) * 10 ** rng.uniform(-1, 2)
        z = rng.uniform(-5, 5, order)
        p = rng.uniform(-3, 8, order)
        Cn = k * roots_poly(-z)
        Cd = roots_poly(-p)
        if rng.random() < 0.5:  # proper but not strictly proper vs strictly proper
            Cn = k * roots_poly(-z[:-1]) if order > 1 else np.array([k])
        chi = pa(pm(a, Cd), pm(b, Cn))
        if hurwitz(chi, 1e-4)[0]:
            found.append((Cn, Cd))
    return found


def q_from_C(F, Cn, Cd):
    """Q = XU - YV with V=S/M, U=CS/M; returned as polynomial ratio via direct algebra on S,C."""
    a, b, L, acl, x0, y0 = F["a"], F["b"], F["L"], F["acl"], F["x0"], F["y0"]
    chi = pa(pm(a, Cd), pm(b, Cn))
    # V = S/M = (a Cd/chi) * (L/a) = L Cd / chi ; U = L Cn / chi
    Qnum = pm(pm(L, L), pa(pm(x0, Cn), neg(pm(y0, Cd))))
    Qden = pm(acl, chi)
    return Qnum, Qden, chi


n_comp, n_comp_ok, worst_rec = 0, 0, 0.0
plants = [(np.array([1.0, 1.0, -2.0]), np.array([1.0, 3.0])),
          (np.array([1.0, -1.0]), np.array([2.0])),
          (np.array([1.0, 0.0, -1.0]), np.array([1.0, 2.0])),
          (np.array([1.0, -0.5, 2.0, 1.0]), np.array([1.0, 1.0]))]
for a, b in plants:
    F = build_factors(a, b)
    for Cn, Cd in stabilizers_by_search(a, b, 15):
        n_comp += 1
        s = w_small
        Pv = pv(b, s) / pv(a, s)
        Cv = pv(Cn, s) / pv(Cd, s)
        S = 1 / (1 + Pv * Cv)
        M = pv(a, s) / pv(F["L"], s)
        N = pv(b, s) / pv(F["L"], s)
        X = pv(F["x0"], s) * pv(F["L"], s) / pv(F["acl"], s)
        Y = pv(F["y0"], s) * pv(F["L"], s) / pv(F["acl"], s)
        V = S / M
        U = Cv * S / M
        Qg = X * U - Y * V
        Qnum, Qden, chi = q_from_C(F, Cn, Cd)
        stable = hurwitz(Qden, 1e-6)[0]
        proper = len(trim(Qnum)) <= len(trim(Qden))
        agree = np.max(np.abs(Qg - pv(Qnum, s) / pv(Qden, s))) / (1 + np.max(np.abs(Qg)))
        Crec = (Y + M * Qg) / (X - N * Qg)
        rec = np.max(np.abs(Crec - Cv)) / (1 + np.max(np.abs(Cv)))
        worst_rec = max(worst_rec, rec, agree)
        n_comp_ok += stable and proper and rec < 1e-6 and agree < 1e-6
c.check("completeness: every searched stabilizer gives Q=XU-YV stable+proper and C=(Y+MQ)/(X-NQ)",
        n_comp >= 40 and n_comp_ok == n_comp, f"{n_comp_ok}/{n_comp}, worst rel err={worst_rec:.1e}")

# non-stabilizing C must give a Q with an RHP pole (completeness map is sharp)
a, b = np.array([1.0, 1.0, -2.0]), np.array([1.0, 3.0])
F = build_factors(a, b)
bad_found = 0
bad_total = 0
for _ in range(400):
    Cn = np.array([rng.uniform(-3, 3)])
    Cd = roots_poly([rng.uniform(-3, 3)])
    chi = pa(pm(a, Cd), pm(b, Cn))
    if hurwitz(chi, -1e-6)[1] < 0.05:  # skip stable / marginal
        continue
    bad_total += 1
    Qnum, Qden, _ = q_from_C(F, Cn, Cd)
    pr = np.roots(trim(Qden))
    zr = np.roots(trim(Qnum))
    rhp = [p for p in pr if p.real > 0.01 and (len(zr) == 0 or np.min(np.abs(zr - p)) > 1e-4)]
    bad_found += len(rhp) > 0
c.check("non-stabilizing C yields Q with an RHP pole (Q not in RH_inf)", bad_total > 50 and bad_found == bad_total,
        f"{bad_found}/{bad_total}")

# ---------------------------------------------------------------- 3. well-posedness / properness
n_sp, n_sp_ok = 0, 0
n_bp, n_bp_ok = 0, 0
improper_hits = 0
for _ in range(200):
    n = int(rng.integers(1, 4))
    bip = rng.random() < 0.5
    a, b = random_plant(n, biproper=bip)
    F = build_factors(a, b)
    if abs(F["x0"][0]) < 1e-2:
        continue
    qn, qd = rand_Q()
    Cn, Cd = youla_C(F, qn, qd)
    big = 1j * 1e7
    M, N, X, Y, Q = ev(F, np.array([big]), qn, qd)
    V = X - N * Q
    if not bip:
        n_sp += 1
        n_sp_ok += len(trim(Cn)) <= len(trim(Cd)) and abs(V[0]) > 1e-6
    else:
        n_bp += 1
        Pinf = b[0] / a[0]
        Cinf = pv(Cn, big) / pv(Cd, big)
        lhs = 1 + Pinf * Cinf
        rhs = 1 / (M[0] * V[0])
        n_bp_ok += abs(lhs - rhs) < 1e-4 * (1 + abs(rhs))
        # force V(inf)=0 with Q = X(inf)/N(inf) + strictly proper: must be improper / ill-posed
        Xinf = F["x0"][0] / F["acl"][0] * 1.0  # X(inf) = lead(x0*L)/lead(acl)
        Ninf = b[0] / 1.0
        # Q2 = ((Xinf/Ninf)(s+1) + 0.7)/(s+1): Q2(inf) = X(inf)/N(inf)
        qn2 = pa(pm(np.array([Xinf / Ninf]), np.array([1.0, 1.0])), np.array([0.7]))
        Cn2, Cd2 = youla_C(F, qn2, np.array([1.0, 1.0]))
        improper_hits += len(trim(Cn2, 1e-8)) > len(trim(Cd2, 1e-8))
c.check("strictly proper P: every Q gives proper C, V(inf)=X(inf)!=0", n_sp > 50 and n_sp_ok == n_sp,
        f"{n_sp_ok}/{n_sp}")
c.check("biproper P: 1+P(inf)C(inf) = 1/(M(inf)V(inf)) (well-posed iff V(inf)!=0)", n_bp > 50 and n_bp_ok == n_bp,
        f"{n_bp_ok}/{n_bp}")
c.check("biproper P: Q(inf)=X(inf)/N(inf) makes C improper (restriction non-vacuous)", improper_hits == n_bp,
        f"{improper_hits}/{n_bp}")

# ---------------------------------------------------------------- 4. step tracking (exact sympy)
s = sp.symbols("s")


def exact_factors(a_expr, b_expr, Lexpr, acl_expr):
    n = sp.degree(a_expr, s)
    xs = sp.symbols(f"x0:{n}")
    ys = sp.symbols(f"y0:{n}")
    x = sum(xs[i] * s**i for i in range(n))
    y = sum(ys[i] * s**i for i in range(n))
    sol = sp.solve(sp.Poly(sp.expand(a_expr * x + b_expr * y - acl_expr), s).all_coeffs(), xs + ys, dict=True)[0]
    x, y = x.subs(sol), y.subs(sol)
    M, N = a_expr / Lexpr, b_expr / Lexpr
    X, Y = x * Lexpr / acl_expr, y * Lexpr / acl_expr
    assert sp.simplify(M * X + N * Y - 1) == 0
    return M, N, X, Y


def S_at0(P, C):
    Sx = sp.cancel(1 / (1 + P * C))
    return sp.limit(Sx, s, 0), Sx


def is_stable_loop(P, C):
    pn, pd = sp.fraction(sp.cancel(P))
    cn, cd = sp.fraction(sp.cancel(C))
    chi = sp.Poly(sp.expand(pd * cd + pn * cn), s)
    r = np.roots([float(v) for v in chi.all_coeffs()])
    return bool(np.max(r.real) < -1e-9)


# neither case
aE, bE = (s - 1) * (s + 3), (s + 2)
ME, NE, XE, YE = exact_factors(aE, bE, (s + 1) ** 2, (s + 2) * (s + 4) * (s + 5))
PE = bE / aE
Q0 = (s + 2) / (s + 3) / 3
C0 = sp.cancel((YE + ME * Q0) / (XE - NE * Q0))
S0, _ = S_at0(PE, C0)
pred0 = sp.simplify(ME.subs(s, 0) * (XE.subs(s, 0) - NE.subs(s, 0) * Q0.subs(s, 0)))
c.check("exact: e(inf)=S(0) equals M(0)[X(0)-N(0)Q(0)] (and nonzero when Q(0)!=X(0)/N(0))",
        sp.simplify(S0 - pred0) == 0 and S0 != 0 and is_stable_loop(PE, C0), f"S(0)={S0}, formula={pred0}")
qstar = sp.simplify(XE.subs(s, 0) / NE.subs(s, 0))
beta = 2
Q1 = Q0 + (qstar - Q0.subs(s, 0)) * beta / (s + beta)
C1 = sp.cancel((YE + ME * Q1) / (XE - NE * Q1))
S1, S1x = S_at0(PE, C1)
c.check("exact: modified Q (strictly proper correction) gives S(0)=0, stable, same Q(inf) and C(inf)",
        S1 == 0 and is_stable_loop(PE, C1) and sp.limit(Q1 - Q0, s, sp.oo) == 0
        and sp.simplify(sp.limit(C1, s, sp.oo) - sp.limit(C0, s, sp.oo)) == 0,
        f"Q*={qstar}, S1(0)={S1}, C(inf)={sp.limit(C1, s, sp.oo)}")

# time simulation of the error for C0 and C1
for label, Cx, target in (("C0", C0, float(S0)), ("C1", C1, 0.0)):
    Sx = sp.cancel(1 / (1 + PE * Cx))
    num, den = sp.fraction(Sx)
    numc = [float(v) for v in sp.Poly(num, s).all_coeffs()]
    denc = [float(v) for v in sp.Poly(den, s).all_coeffs()]
    slow = np.min(np.abs(np.roots(denc).real))
    T = np.linspace(0, 25 / slow, 20000)
    _, e = signal.step((numc, denc), T=T)
    from scipy.integrate import solve_ivp
    As, Bs, Cs, Ds = signal.tf2ss(numc, denc)
    samples = np.linspace(0, T[-1], 501)
    outputs = []
    for method in ('RK45', 'Radau'):
        sol = solve_ivp(lambda t, x: As @ x + Bs[:, 0], (0, T[-1]),
                        np.zeros(len(As)), method=method, t_eval=samples,
                        rtol=1e-10, atol=1e-12)
        outputs.append((Cs @ sol.y + Ds[0, 0]).ravel())
        c.check(f'{label} {method} succeeds and approaches exact DC error',
                sol.success and abs(outputs[-1][-1] - target) < 1e-4, '')
    c.check(f'{label}: RK45 and Radau agree',
            np.max(np.abs(outputs[0] - outputs[1])) < 1e-8, '')
    c.check(f"time sim: unit-step error e(T) for {label} matches predicted {target:.4g}",
            abs(e[-1] - target) < 1e-4, f"e(T)={e[-1]:.6g}, T={T[-1]:.3g}")

# origin zero: S(0)=1 for every Q
aZ, bZ = (s - 1) * (s + 2), s
MZ, NZ, XZ, YZ = exact_factors(aZ, bZ, (s + 1) ** 2, (s + 3) * (s + 4) * (s + 6))
PZ = bZ / aZ
vals, stab = [], []
for qq in [sp.Integer(0), sp.Integer(5), (3 * s - 7) / (s + 2), 40 / (s**2 + s + 3), (-2 * s**2 + 1) / ((s + 1) * (s + 5))]:
    Cq = sp.cancel((YZ + MZ * qq) / (XZ - NZ * qq))
    vals.append(S_at0(PZ, Cq)[0])
    stab.append(is_stable_loop(PZ, Cq))
c.check("origin zero: S(0)=1 for all Youla Q (tracking impossible), and S(0)=M(0)X(0)=1",
        all(v == 1 for v in vals) and all(stab) and sp.simplify(MZ.subs(s, 0) * XZ.subs(s, 0)) == 1,
        f"S(0) values={vals}")
# any controller with an integrator cannot stabilise a plant with an origin zero (char poly root at 0)
chi0 = sp.expand(aZ * s + bZ * sp.Symbol("k"))
c.check("origin zero: C with integrator gives char poly root at s=0 (cannot help)", chi0.subs(s, 0) == 0,
        f"chi(0)={chi0.subs(s, 0)}")

# origin pole: S(0)=0 for all Q
aI, bI = s * (s - 2), (s + 1)
MI, NI, XI, YI = exact_factors(aI, bI, (s + 1) ** 2, (s + 2) * (s + 3) * (s + 4))
PI = bI / aI
vals, stab = [], []
for qq in [sp.Integer(0), sp.Integer(-3), (3 * s - 7) / (s + 2), 40 / (s**2 + s + 3), (2 * s + 9) / (s + 10)]:
    Cq = sp.cancel((YI + MI * qq) / (XI - NI * qq))
    vals.append(S_at0(PI, Cq)[0])
    stab.append(is_stable_loop(PI, Cq))
c.check("origin pole: S(0)=0 for every Youla Q (always tracks)", all(v == 0 for v in vals) and all(stab),
        f"S(0) values={vals}")

# ---------------------------------------------------------------- 5. random numeric tracking check
n_tr, n_tr_ok = 0, 0
while n_tr < 150:
    n = int(rng.integers(1, 4))
    a, b = random_plant(n, biproper=rng.random() < 0.3)
    F = build_factors(a, b)
    if abs(F["x0"][0]) < 1e-2:
        continue
    qn, qd = rand_Q()
    M0, N0, X0, Y0, Q0v = [v[0] for v in ev(F, np.array([0.0]), qn, qd)]
    qs = X0 / N0
    beta = rng.uniform(0.5, 5)
    # Qnew = Q + (qs - Q(0)) * beta/(s+beta)
    qn_new = pa(pm(qn, [1.0, beta]), pm(qd, [(qs - Q0v) * beta]))
    qd_new = pm(qd, [1.0, beta])
    Cn, Cd = youla_C(F, qn_new, qd_new)
    if len(trim(Cn)) > len(trim(Cd)):
        continue
    n_tr += 1
    chi = pa(pm(a, Cd), pm(b, Cn))
    S0v = pv(a, 0.0) * pv(Cd, 0.0) / pv(chi, 0.0)  # direct 1/(1+PC) at 0
    n_tr_ok += hurwitz(chi)[0] and abs(S0v) < 1e-8
c.check("random 'neither' plants: Q(0)=X(0)/N(0) via strictly proper correction -> stable and S(0)=0",
        n_tr_ok == n_tr, f"{n_tr_ok}/{n_tr}")

# ---------------------------------------------------------------- 6. limiting cases / units
# stable P: M=1,N=P,X=1,Y=0 => C=Q/(1-PQ), S=1-PQ, tracking iff Q(0)=1/P(0)
Ps = 2 / ((s + 1) * (s + 3))
Qs = sp.Rational(3, 2) * 4 / (s + 4)  # Q(0)=3/2 = 1/P(0)
Cs = sp.cancel(Qs / (1 - Ps * Qs))
Ss = sp.cancel(1 / (1 + Ps * Cs))
c.check("limit: stable P (M=1,X=1,Y=0) gives IMC form, S=1-PQ, S(0)=0 when Q(0)=1/P(0)",
        sp.simplify(Ss - (1 - Ps * Qs)) == 0 and sp.limit(Ss, s, 0) == 0 and is_stable_loop(Ps, Cs),
        f"S(0)={sp.limit(Ss, s, 0)}")
# Q=0 recovers nominal controller Y/X
c.check("limit: Q=0 gives C=Y/X", sp.simplify(sp.cancel((YE + ME * 0) / (XE - NE * 0)) - YE / XE) == 0, "")
# units: P->kP, N->kN, Y->Y/k, Q->Q/k leaves S unchanged and C->C/k; tracking value X(0)/N(0) scales 1/k
k = sp.Rational(7, 3)
Ck = sp.cancel((YE / k + ME * Q0 / k) / (XE - k * NE * Q0 / k))
c.check("units: scaling P by k, (Y,Q) by 1/k keeps S, C scales 1/k, Q* scales 1/k",
        sp.simplify(Ck - C0 / k) == 0
        and sp.simplify(1 / (1 + k * PE * Ck) - 1 / (1 + PE * C0)) == 0
        and sp.simplify(XE.subs(s, 0) / (k * NE.subs(s, 0)) - qstar / k) == 0, f"k={k}")

c.finish()
