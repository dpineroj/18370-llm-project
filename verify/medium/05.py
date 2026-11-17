"""Verify 1.5.medium: the nine maps are +/- {S, T, PS, CS}; stability of the pair {PS, CS} implies internal stability."""

import pathlib
import sys
from fractions import Fraction

import numpy as np
import sympy as sp


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.5.medium")
s = sp.symbols("s")
rng = np.random.default_rng(1505)


# ---------------------------------------------------------------- exact helpers
def hurwitz(poly):
    """Exact strict-Hurwitz test (Routh array over the rationals)."""
    coeffs = [Fraction(int(sp.numer(a)), int(sp.denom(a))) for a in sp.Poly(poly, s).all_coeffs()]
    while coeffs and coeffs[0] == 0:
        coeffs.pop(0)
    if not coeffs:
        return False
    if coeffs[0] < 0:
        coeffs = [-a for a in coeffs]
    n = len(coeffs) - 1
    if n == 0:
        return coeffs[0] != 0
    r0 = coeffs[0::2]
    r1 = coeffs[1::2]
    w = len(r0)
    r0 = r0 + [Fraction(0)] * (w - len(r0))
    r1 = r1 + [Fraction(0)] * (w - len(r1))
    for _ in range(n):
        if r1[0] <= 0:
            return False
        new = [(r1[0] * r0[i + 1] - r0[0] * r1[i + 1]) / r1[0] for i in range(w - 1)] + [Fraction(0)]
        r0, r1 = r1, new
    return True


def stable_tf(num, den):
    """Stability of num/den after exact cancellation of common factors."""
    pn, pd = sp.Poly(num, s), sp.Poly(den, s)
    if pn.is_zero:
        return True
    g = sp.gcd(pn, pd)
    return hurwitz(sp.div(pd, g)[0].as_expr())


def poly_coeffs(p):
    return [float(a) for a in sp.Poly(p, s).all_coeffs()]


def realize(num, den):
    """Controllable-canonical (minimal for coprime num/den) realization; zero states if den is constant."""
    pd = sp.Poly(den, s)
    lc = pd.LC()
    pd = sp.Poly(den / lc, s)
    pn = sp.Poly(num / lc, s)
    nst = pd.degree()
    q, rem = sp.div(pn, pd)
    D = np.array([[float(q.as_expr())]])
    if nst == 0:
        return np.zeros((0, 0)), np.zeros((0, 1)), np.zeros((1, 0)), D
    a = [float(x) for x in pd.all_coeffs()[1:]]
    rc = [float(x) for x in rem.all_coeffs()]
    rc = [0.0] * (nst - len(rc)) + rc
    A = np.zeros((nst, nst))
    A[0, :] = -np.array(a)
    A[1:, :-1] += np.eye(nst - 1)
    B = np.zeros((nst, 1))
    B[0, 0] = 1.0
    C = np.array([rc])
    return A, B, C, D


def closed_loop(Np, Dp, Nc, Dc):
    """Interconnect e = r - y - n, u = C e, y = P(u + d) from state-space pieces."""
    Ap, Bp, Cp, Dpp = realize(Np, Dp)
    Ac, Bc, Cc, Dk = realize(Nc, Dc)
    np_, nc_ = Ap.shape[0], Ac.shape[0]
    dk = float(Dk[0, 0]) if Dk.size else 0.0
    assert abs(float(Dpp[0, 0])) < 1e-14
    # inputs w = (r, d, n); e = r - n - Cp xp ; u = Cc xc + dk e ; y = Cp xp
    Ce = np.hstack([-Cp, np.zeros((1, nc_))])
    De = np.array([[1.0, 0.0, -1.0]])
    Cu = np.hstack([np.zeros((1, np_)), Cc]) + dk * Ce
    Du = dk * De
    Cy = np.hstack([Cp, np.zeros((1, nc_))])
    Dy = np.zeros((1, 3))
    # xp' = Ap xp + Bp (u + d) ; xc' = Ac xc + Bc e
    A = np.zeros((np_ + nc_, np_ + nc_))
    A[:np_, :np_] = Ap
    A[:np_, :] += Bp @ Cu
    A[np_:, np_:] = Ac
    A[np_:, :] += Bc @ Ce
    Bw = np.zeros((np_ + nc_, 3))
    Bw[:np_, :] = Bp @ (Du + np.array([[0.0, 1.0, 0.0]]))
    Bw[np_:, :] = Bc @ De
    Cout = np.vstack([Ce, Cu, Cy])
    Dout = np.vstack([De, Du, Dy])
    return A, Bw, Cout, Dout


# ---------------------------------------------------------------- 1. symbolic table
P, C, r, d, n, e, u, y = sp.symbols("P C r d n e u y")
sol = sp.solve([sp.Eq(e, r - y - n), sp.Eq(u, C * e), sp.Eq(y, P * (u + d))], [e, u, y], dict=True)[0]
Ssym = 1 / (1 + P * C)
Tsym = P * C / (1 + P * C)
claimed = {
    (e, r): Ssym, (e, d): -P * Ssym, (e, n): -Ssym,
    (u, r): C * Ssym, (u, d): -Tsym, (u, n): -C * Ssym,
    (y, r): Tsym, (y, d): P * Ssym, (y, n): -Tsym,
}
bad = []
for (out, inp), val in claimed.items():
    got = sp.diff(sol[out], inp)
    if sp.simplify(got - val) != 0:
        bad.append(f"{out}<-{inp}: got {sp.simplify(got)}")
c.check("nine-entry table matches symbolic solution of the loop equations", len(bad) == 0,
        "; ".join(bad) if bad else "all 9 entries equal")
# also check entries are linear (other inputs set to zero gives same partials)
lin_ok = all(sp.simplify(sol[o] - sum(sp.diff(sol[o], i) * i for i in (r, d, n))) == 0 for o in (e, u, y))
c.check("closed-loop maps are linear in (r,d,n) (superposition used by table)", lin_ok, "")

# ---------------------------------------------------------------- 2. random instances
lin_pool = [s + 1, s + 2, s + 3, s, s - 1, s - 2]
quad_pool = [s**2 + 1, s**2 + 2 * s + 2, s**2 - 2 * s + 5, s**2 + 4]
pool = lin_pool + quad_pool
pool_deg = [1] * len(lin_pool) + [2] * len(quad_pool)


def prod(fs):
    out = sp.Integer(1)
    for f in fs:
        out = out * f
    return sp.expand(out)


def pick_factors(max_deg, allowed, prefer=None, min_deg=0):
    """Random multiset of factors from `allowed` indices with total degree in [min_deg, max_deg]."""
    for _ in range(50):
        target = int(rng.integers(min_deg, max_deg + 1)) if max_deg >= min_deg else 0
        fs, deg = [], 0
        tries = 0
        while deg < target and tries < 20:
            tries += 1
            src = prefer if (prefer and rng.random() < 0.7) else allowed
            if not src:
                src = allowed
            if not src:
                break
            k = int(rng.choice(src))
            if deg + pool_deg[k] <= target:
                fs.append(k)
                deg += pool_deg[k]
        if deg >= min_deg:
            return fs, deg
    return [], 0


def gain():
    return sp.Rational(int(rng.choice([-3, -2, -1, 1, 2, 3, 5])), int(rng.choice([1, 2, 3])))


N_INST = 140
N_TARGET = 50
mismatch_pair, mismatch_all, mismatch_det, mismatch_tf = [], [], [], []
stats = {"unstable": 0, "pair_stable_cancel": 0, "ST_ok_unstable": 0, "PS_ok_unstable": 0, "CS_ok_unstable": 0}
idx_all = list(range(len(pool)))
ZTEST = (0.37 + 1.91j, -0.83 + 0.55j, 2.2 - 1.3j)


def run_instance(it, Np, Dp, Nc, Dc):
    phi = sp.expand(Dp * Dc + Np * Nc)
    phiH = hurwitz(phi)
    sS = stable_tf(Dp * Dc, phi)
    sT = stable_tf(Np * Nc, phi)
    sPS = stable_tf(Np * Dc, phi)
    sCS = stable_tf(Dp * Nc, phi)
    cancel = sp.degree(sp.gcd(sp.Poly(Np * Nc, s), sp.Poly(Dp * Dc, s))) > 0
    if (sPS and sCS) != phiH:
        mismatch_pair.append((Np, Dp, Nc, Dc))
    if (sS and sT and sPS and sCS) != phiH:
        mismatch_all.append((Np, Dp, Nc, Dc))
    if not phiH:
        stats["unstable"] += 1
        stats["ST_ok_unstable"] += int(sS and sT)
        stats["PS_ok_unstable"] += int(sPS)
        stats["CS_ok_unstable"] += int(sCS)
    if sPS and sCS and cancel:
        stats["pair_stable_cancel"] += 1
    # numerical: char poly of the interconnection equals phi; transfer matrix equals table
    A, Bw, Co, Do = closed_loop(Np, Dp, Nc, Dc)
    cphi, cnp, cdp, cnc, cdc = (poly_coeffs(x) for x in (phi, Np, Dp, Nc, Dc))
    lead = cphi[0]
    for z in ZTEST:
        fz = np.polyval(cphi, z)
        det = np.linalg.det(z * np.eye(A.shape[0]) - A)
        if abs(det * lead - fz) > 1e-7 * max(1.0, abs(fz)):
            mismatch_det.append((it, z, det * lead, fz))
        G = Co @ np.linalg.solve(z * np.eye(A.shape[0]) - A, Bw) + Do
        Pz = np.polyval(cnp, z) / np.polyval(cdp, z)
        Cz = np.polyval(cnc, z) / np.polyval(cdc, z)
        Sz = 1 / (1 + Pz * Cz)
        Tz = 1 - Sz
        Gtab = np.array([[Sz, -Pz * Sz, -Sz], [Cz * Sz, -Tz, -Cz * Sz], [Tz, Pz * Sz, -Tz]])
        if np.max(np.abs(G - Gtab)) > 1e-7 * max(1.0, np.max(np.abs(Gtab))):
            mismatch_tf.append((it, z))


for it in range(N_INST):
    dp_f, dp_deg = pick_factors(4, idx_all, min_deg=1)
    if dp_deg == 0:
        continue
    np_allowed = [k for k in idx_all if k not in dp_f]
    np_f, _ = pick_factors(dp_deg - 1, np_allowed)
    dc_pref = [k for k in np_f if k not in dp_f]  # bias toward cancellations of plant zeros
    dc_f, dc_deg = pick_factors(3, idx_all, prefer=dc_pref)
    nc_allowed = [k for k in idx_all if k not in dc_f]
    nc_pref = [k for k in dp_f if k in nc_allowed]  # bias toward cancellations of plant poles
    nc_f, _ = pick_factors(dc_deg, nc_allowed, prefer=nc_pref)
    Np = gain() * prod([pool[k] for k in np_f])
    Dp = prod([pool[k] for k in dp_f])
    Nc = gain() * prod([pool[k] for k in nc_f])
    Dc = prod([pool[k] for k in dc_f])
    if it % 7 == 0:  # occasionally a generic (random-coefficient) controller of same degree
        Nc = sp.expand(sum(sp.Integer(int(rng.integers(-4, 5))) * s**k for k in range(dc_deg + 1)))
        if sp.Poly(Nc, s).is_zero or sp.degree(sp.gcd(Nc, Dc), s) > 0:
            Nc = gain()
    run_instance(it, Np, Dp, Nc, Dc)

# targeted batch: low-gain loops with deliberate stable and unstable pole/zero cancellations
stable_lin = [s + 1, s + 2, s + 3]
for it in range(N_TARGET):
    extra = [s, s - 1, s**2 + 1, s + 4][it % 4]  # possibly marginal/unstable plant pole
    canc = stable_lin[int(rng.integers(0, 3))]
    other = [f for f in stable_lin if f != canc][int(rng.integers(0, 2))]
    Dp = sp.expand(canc * other * (extra if it % 3 else 1))
    Np = sp.Rational(int(rng.integers(1, 6)), 2) * (s + 5 if it % 2 else 1)
    k = sp.Rational(int(rng.integers(1, 12)), 4)
    if it % 5 == 4 and sp.Poly(Dp, s).degree() >= 2 and sp.rem(Dp, s - 1, s) == 0:
        Nc, Dc = k * (s - 1), sp.expand((s + 6) * (s + 7))  # unstable pole cancellation
    else:
        Nc, Dc = k * canc * (s + 8), sp.expand((s + 6) * (s + 7))  # stable pole cancellation
    run_instance(1000 + it, Np, Dp, Nc, Dc)

n_internal_unstable = stats["unstable"]
n_pair_stable_with_cancel = stats["pair_stable_cancel"]
n_ST_ok_unstable = stats["ST_ok_unstable"]
n_PS_only = stats["PS_ok_unstable"]
n_CS_only = stats["CS_ok_unstable"]

c.check("random instances: {PS, CS} stable <=> phi Hurwitz (exact Routh, exact gcd cancellation)",
        len(mismatch_pair) == 0,
        f"{N_INST}+{N_TARGET} instances, {n_internal_unstable} internally unstable, mismatches={len(mismatch_pair)}"
        + (f", first={mismatch_pair[0]}" if mismatch_pair else ""))
c.check("random instances: all nine stable <=> phi Hurwitz", len(mismatch_all) == 0,
        f"mismatches={len(mismatch_all)}")
c.check("det(sI - A_cl) of state-space interconnection equals phi (minimal realizations)",
        len(mismatch_det) == 0, f"mismatches={len(mismatch_det)}" + (f", first={mismatch_det[0]}" if mismatch_det else ""))
c.check("state-space transfer matrix (r,d,n)->(e,u,y) equals the table at random complex s",
        len(mismatch_tf) == 0, f"mismatches={len(mismatch_tf)}")
c.check("random test is non-trivial (unstable cases with hidden modes and stable cases with cancellations)",
        n_internal_unstable >= 30 and n_pair_stable_with_cancel >= 10 and n_ST_ok_unstable >= 1,
        f"unstable={n_internal_unstable}, stable pair w/ cancellation={n_pair_stable_with_cancel}, "
        f"S&T stable but unstable={n_ST_ok_unstable}, PS stable but unstable={n_PS_only}, CS stable but unstable={n_CS_only}")

# ---------------------------------------------------------------- 3. claimed counterexamples (exact)
P1, C1 = 1 / (s - 1), (s - 1) / (s + 1)
S1 = sp.cancel(1 / (1 + P1 * C1))
T1 = sp.cancel(P1 * C1 / (1 + P1 * C1))
PS1 = sp.cancel(P1 / (1 + P1 * C1))
CS1 = sp.cancel(C1 / (1 + P1 * C1))
phi1 = sp.expand((s - 1) * (s + 1) + 1 * (s - 1))


def tf_stable(expr):
    nn, dd = sp.fraction(sp.cancel(expr))
    return stable_tf(nn, dd)


ok1 = (sp.simplify(S1 - (s + 1) / (s + 2)) == 0 and sp.simplify(T1 - 1 / (s + 2)) == 0
       and sp.simplify(CS1 - (s - 1) / (s + 2)) == 0
       and sp.simplify(PS1 - (s + 1) / ((s - 1) * (s + 2))) == 0
       and tf_stable(S1) and tf_stable(T1) and tf_stable(CS1) and not tf_stable(PS1)
       and sp.expand(phi1 - (s - 1) * (s + 2)) == 0)
c.check("counterexample 1: S, T, CS stable but PS unstable, phi=(s-1)(s+2)", ok1,
        f"S={S1}, T={T1}, CS={CS1}, PS={PS1}, phi={sp.factor(phi1)}")

P2, C2 = (s - 1) / (s + 1) ** 2, 1 / (s - 1)
PS2 = sp.cancel(P2 / (1 + P2 * C2))
CS2 = sp.cancel(C2 / (1 + P2 * C2))
ok2 = (sp.simplify(PS2 - (s - 1) / (s**2 + 2 * s + 2)) == 0
       and sp.simplify(CS2 - (s + 1) ** 2 / ((s - 1) * (s**2 + 2 * s + 2))) == 0
       and tf_stable(PS2) and not tf_stable(CS2))
c.check("counterexample 2: PS stable but CS unstable", ok2, f"PS={PS2}, CS={sp.factor(CS2)}")

# ---------------------------------------------------------------- 4. limiting / special cases
# (a) static controller C = k, P = 1/(s-1): phi = s - 1 + k; Hurwitz iff k > 1 (boundary k = 1 excluded)
ks = [sp.Rational(a, 4) for a in range(-8, 17)]
lim_ok = True
for k in ks:
    phik = s - 1 + k
    pair = stable_tf(1, phik) and stable_tf(k * (s - 1), phik)
    lim_ok &= (pair == hurwitz(phik)) and (hurwitz(phik) == (k > 1))
c.check("limit: static gain C=k on P=1/(s-1); pair stable <=> k>1 exactly (k=1 boundary unstable)", lim_ok,
        f"k swept over {len(ks)} rationals in [-2,4]")
# (b) C = 0 on unstable plant: PS = P unstable flags instability; on stable plant all stable
okb = (not stable_tf(1, s - 1)) and stable_tf(1, s + 1)
c.check("limit: C=0, PS reduces to P (unstable P detected, stable P accepted)", okb, "")
# (c) high-frequency limits: S->1, T->0, PS->0, CS->C(inf) for a biproper C
Pz = lambda z: (z + 3) / (z**2 + z + 1)
Cz = lambda z: (2 * z + 1) / (z - 4)
zbig = 1e7j
Sb = 1 / (1 + Pz(zbig) * Cz(zbig))
okc = abs(Sb - 1) < 1e-5 and abs(1 - Sb) < 1e-5 and abs(Pz(zbig) * Sb) < 1e-5 and abs(Cz(zbig) * Sb - 2) < 1e-5
c.check("properness/high-frequency limits S->1, T->0, PS->0, CS->C(inf)", okc, f"S(1e7j)={Sb:.3g}")
# (d) units/scaling: P -> aP, C -> C/a leaves phi roots (internal stability) unchanged; PS scales by a
a = sp.Rational(7, 3)
A1, _, _, _ = closed_loop(3 * (s + 5), (s - 2) * (s + 4), 2 * s + 1, s + 6)
A2, _, _, _ = closed_loop(a * 3 * (s + 5), (s - 2) * (s + 4), (2 * s + 1) / a, s + 6)
ev1 = np.sort_complex(np.linalg.eigvals(A1))
ev2 = np.sort_complex(np.linalg.eigvals(A2))
phiA = sp.expand((s - 2) * (s + 4) * (s + 6) + 3 * (s + 5) * (2 * s + 1))
okd = np.allclose(ev1, ev2, atol=1e-8) and (bool(np.all(ev1.real < 0)) == hurwitz(phiA))
c.check("units: scaling P by a and C by 1/a leaves closed-loop eigenvalues (internal stability) unchanged", okd,
        f"eig={np.round(ev1, 4)}, hurwitz(phi)={hurwitz(phiA)}")

c.finish()
