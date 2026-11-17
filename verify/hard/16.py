"""Verify 1.16.hard: gamma < 1/(||U||_inf+||V||_inf) guarantees robust internal stability under coprime-factor perturbations."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.16.hard")
rng = np.random.default_rng(1616)

pm, pa, pv = np.polymul, np.polyadd, np.polyval


def trim(p, tol=1e-12):
    p = np.atleast_1d(np.asarray(p, dtype=float))
    scale = max(np.max(np.abs(p)), 1e-300)
    k = 0
    while k < len(p) - 1 and abs(p[k]) <= tol * scale:
        k += 1
    return p[k:]


def max_re(p):
    r = np.roots(trim(p))
    return np.max(r.real) if len(r) else -np.inf


def roots_poly(rts):
    return np.real(np.poly(rts))


def dioph(a, b, acl, n):
    a = np.concatenate([np.zeros(n + 1 - len(a)), a])
    b = np.concatenate([np.zeros(n + 1 - len(b)), b])
    cols = []
    for poly in (a, b):
        for k in range(n):
            e = np.zeros(n)
            e[k] = 1.0
            cols.append(np.convolve(poly, e))
    sol = np.linalg.solve(np.column_stack(cols), acl)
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


def random_system():
    """Random P=b/a (unstable poles allowed), coprime factors N=b/L, M=a/L, U=y0 L/acl, V=x0 L/acl."""
    while True:
        n = int(rng.integers(1, 4))
        prt = list(rng.uniform(-3, 3, n))
        prt[0] = rng.uniform(0.2, 2.5)
        m = n if rng.random() < 0.3 else int(rng.integers(0, n))
        zrt = list(rng.uniform(-3, 3, m))
        if m and np.min(np.abs(np.subtract.outer(prt, zrt))) < 0.3:
            continue
        a = roots_poly(prt) * rng.uniform(0.5, 2)
        b = (roots_poly(zrt) if m else np.array([1.0])) * rng.choice([-1, 1]) * rng.uniform(0.3, 3)
        L = roots_poly(-rng.uniform(0.5, 3, n))
        acl = roots_poly(rand_stable_roots(2 * n - 1))
        x0, y0 = dioph(a, b, acl, n)
        if abs(x0[0]) < 1e-2:
            continue
        return dict(a=a, b=b, L=L, acl=acl, x0=x0, y0=y0, n=n)


def hinf(num, den, w):
    """sup |num/den| over grid w (includes 0 and a very large frequency), refined by local golden search."""
    s = 1j * w
    mag = np.abs(pv(num, s) / pv(den, s))
    i = int(np.argmax(mag))
    best = mag[i]
    lo, hi = w[max(i - 1, 0)], w[min(i + 1, len(w) - 1)]
    ww = np.linspace(lo, hi, 2001)
    best = max(best, np.max(np.abs(pv(num, 1j * ww) / pv(den, 1j * ww))))
    return best, w[i]


w = np.concatenate([[0.0], np.logspace(-4, 5, 100_000), [1e9]])


def UV(F):
    LU = pm(F["y0"], F["L"])
    LV = pm(F["x0"], F["L"])
    return LU, LV, F["acl"]


def char_poly(F, gN, hN, gM, hM):
    """Closed-loop characteristic polynomial for P_D=(N+dN)/(M+dM), C=y0/x0 (non-reduced; Hurwitz => internally stable)."""
    a, b, L, x0, y0 = F["a"], F["b"], F["L"], F["x0"], F["y0"]
    pn = pm(pa(pm(b, hN), pm(gN, L)), hM)  # numerator of P_D
    pd = pm(pa(pm(a, hM), pm(gM, L)), hN)  # denominator of P_D
    return pa(pm(pd, x0), pm(pn, y0)), pn, pd


def rand_pert(gamma):
    """Random stable proper perturbation g/h scaled to H-inf norm exactly gamma (on the grid)."""
    kind = rng.integers(0, 4)
    if kind == 0:
        return np.array([gamma * rng.choice([-1, 1])]), np.array([1.0])
    if kind == 1:  # first-order all-pass, |.|=1 everywhere
        al = rng.uniform(0.1, 10)
        return gamma * rng.choice([-1, 1]) * np.array([-1.0, al]), np.array([1.0, al])
    k = int(rng.integers(1, 4))
    h = roots_poly(rand_stable_roots(k, 0.05, 5))
    g = rng.normal(size=int(rng.integers(1, k + 2)))
    nrm, _ = hinf(g, h, w[::5])
    return g * gamma / nrm, h


def allpass_with_phase(theta, w0):
    """Real first-order all-pass (or +-1) with phase theta at w0: returns (g,h), |g/h|=1."""
    theta = (theta + np.pi) % (2 * np.pi) - np.pi  # (-pi, pi]
    if w0 == 0 or abs(np.sin(theta)) < 1e-9:
        return np.array([np.sign(np.cos(theta)) or 1.0]), np.array([1.0])
    sign = 1.0
    if theta > 0:
        theta -= np.pi
        sign = -1.0
    al = w0 / np.tan(-theta / 2)
    return sign * np.array([-1.0, al]), np.array([1.0, al])


# ---------------------------------------------------------------- 1. random robust-stability sweep
n_sys, n_ok, n_gain_ok, worst_ratio, n_g4 = 0, 0, 0, 0.0, 0
tight_hits, tight_total = 0, 0
nom_ok = 0
worst_F = 0.0
for it in range(120):
    F = random_system()
    LU, LV, acl = UV(F)
    nU, _ = hinf(LU, acl, w)
    nV, _ = hinf(LV, acl, w)
    bound = 1.0 / (nU + nV)
    s = 1j * w
    Uw, Vw = pv(LU, s) / pv(acl, s), pv(LV, s) / pv(acl, s)
    # nominal Bezout and nominal stability (gamma = 0 limit)
    chi0, _, _ = char_poly(F, np.array([0.0]), np.array([1.0]), np.array([0.0]), np.array([1.0]))
    Mw, Nw = pv(F["a"], s) / pv(F["L"], s), pv(F["b"], s) / pv(F["L"], s)
    nom_ok += max_re(chi0) < -1e-8 and np.max(np.abs(Mw * Vw + Nw * Uw - 1)) < 1e-8
    # worst-aligned frequency for the tighter bound sup(|U|+|V|)
    tot = np.abs(Uw) + np.abs(Vw)
    iw = int(np.argmax(tot))
    w0 = w[iw]
    for trial in range(6):
        n_sys += 1
        gamma = bound * (0.999 if trial < 2 else rng.uniform(0.3, 0.999))
        if trial < 2:
            # adversarial: dM V = -gamma|V|, dN U = -gamma|U| at w0
            th_M = np.pi - np.angle(Vw[iw])
            th_N = np.pi - np.angle(Uw[iw])
            gM, hM = allpass_with_phase(th_M, w0)
            gN, hN = allpass_with_phase(th_N, w0)
            gM, gN = gM * gamma, gN * gamma
            if trial == 1:
                gM, gN = -gM, -gN
        else:
            gN, hN = rand_pert(gamma)
            gM, hM = rand_pert(gamma)
        chi, pn, pd = char_poly(F, gN, hN, gM, hM)
        stable = max_re(chi) < -1e-9
        n_ok += stable
        # small-gain bound on F = dM V + dN U along the grid
        dM = pv(gM, s) / pv(hM, s)
        dN = pv(gN, s) / pv(hN, s)
        Fw = dM * Vw + dN * Uw
        worst_F = max(worst_F, np.max(np.abs(Fw)))
        n_gain_ok += np.max(np.abs(Fw)) <= gamma * (nU + nV) * (1 + 1e-9) + 1e-12
        # perturbed four maps vs direct definitions (on a smaller grid)
        ss = s[::200]
        Pd = pv(pn, ss) / pv(pd, ss)
        Cw = pv(F["y0"], ss) / pv(F["x0"], ss)
        Sd = 1 / (1 + Pd * Cw)
        MD = pv(F["a"], ss) / pv(F["L"], ss) + pv(gM, ss) / pv(hM, ss)
        ND = pv(F["b"], ss) / pv(F["L"], ss) + pv(gN, ss) / pv(hN, ss)
        Us, Vs = Uw[::200], Vw[::200]
        DD = MD * Vs + ND * Us
        err = max(np.max(np.abs(Sd - MD * Vs / DD)), np.max(np.abs(Pd * Sd - ND * Vs / DD)),
                  np.max(np.abs(Cw * Sd - MD * Us / DD)), np.max(np.abs(Pd * Cw * Sd - ND * Us / DD)))
        n_g4 += err < 1e-6 * (1 + np.max(np.abs(Sd)))
    # sensitivity demo: at gamma_tight = 1/(|U(jw0)|+|V(jw0)|) the aligned perturbation puts D_Delta(jw0)=0
    tight_total += 1
    if iw == len(w) - 1:
        # sup attained at s=inf: aligned constant perturbation makes D_Delta(inf)=0, i.e. the perturbed
        # loop is ill-posed; detected independently as a drop in the characteristic-polynomial degree
        n = F["n"]
        Vinf = F["x0"][0] / F["acl"][0]
        Uinf = F["y0"][0] / F["acl"][0]
        gt = 1.0 / (abs(Uinf) + abs(Vinf))
        gM, hM = np.array([-gt * np.sign(Vinf)]), np.array([1.0])
        gN, hN = np.array([-gt * np.sign(Uinf)]), np.array([1.0])
        chi, _, _ = char_poly(F, gN, hN, gM, hM)
        chi = np.concatenate([np.zeros(2 * n - len(chi)), chi])
        tight_hits += abs(chi[0]) < 1e-9 * np.max(np.abs(chi))
    else:
        gt = 1.0 / tot[iw]
        gM, hM = allpass_with_phase(np.pi - np.angle(Vw[iw]), w0)
        gN, hN = allpass_with_phase(np.pi - np.angle(Uw[iw]), w0)
        chi, _, _ = char_poly(F, gN * gt, hN, gM * gt, hM)
        tight_hits += max_re(chi) > -1e-5
    worst_ratio = max(worst_ratio, bound / gt)

c.check("gamma=0 limit: nominal loop internally stable and MV+NU=1", nom_ok == 120, f"{nom_ok}/120")
c.check("all perturbations with gamma<1/(||U||+||V||) (random + phase-aligned worst case) keep char poly Hurwitz",
        n_ok == n_sys, f"{n_ok}/{n_sys} stable")
c.check("small gain premise: sup|dM V + dN U| <= gamma(||U||+||V||) < 1 on 1e5-point grid",
        n_gain_ok == n_sys and worst_F < 1, f"{n_gain_ok}/{n_sys}, worst sup|F|={worst_F:.4f}")
c.check("perturbed maps S,PS,CS,T equal M_D V/D, N_D V/D, M_D U/D, N_D U/D (direct 1/(1+P_D C))",
        n_g4 == n_sys, f"{n_g4}/{n_sys}")
c.check("claimed bound <= tighter bound 1/sup(|U|+|V|) (so it is inside the safe region)", worst_ratio <= 1 + 1e-9,
        f"max bound/gamma_tight={worst_ratio:.6f}")
c.check("test sensitivity: at gamma=1/(|U|+|V|)(jw0) the aligned perturbation reaches the jw-axis (or s=inf: ill-posed)",
        tight_hits == tight_total, f"{tight_hits}/{tight_total} marginal/unstable")

# ---------------------------------------------------------------- 2. stress: just below bound, many random draws on a few systems
n_st, n_st_ok = 0, 0
for _ in range(10):
    F = random_system()
    LU, LV, acl = UV(F)
    nU, _ = hinf(LU, acl, w)
    nV, _ = hinf(LV, acl, w)
    gamma = 0.995 / (nU + nV)
    for _ in range(40):
        gN, hN = rand_pert(gamma)
        gM, hM = rand_pert(gamma)
        chi, _, _ = char_poly(F, gN, hN, gM, hM)
        n_st += 1
        n_st_ok += max_re(chi) < -1e-9
c.check("stress: 400 random perturbations at 0.995x bound all stabilised", n_st_ok == n_st, f"{n_st_ok}/{n_st}")

# ---------------------------------------------------------------- 3. exact limiting case: U=0, V=1, M=1, N=1/(s+1)
s = sp.symbols("s")
Nx, Mx, Ux, Vx = 1 / (s + 1), sp.Integer(1), sp.Integer(0), sp.Integer(1)
bez = sp.simplify(Mx * Vx + Nx * Ux)
bnd = 1 / (0 + 1)
# equality gamma=bound: dM=-1 makes M_D=0 -> D_D = 0 identically: not stabilised (equality not certified)
dM = sp.Integer(-1)
DD = sp.simplify((Mx + dM) * Vx + Nx * Ux)
c.check("exact: U=0,V=1 example, bound=1; at gamma=1 dM=-1 gives D_Delta=0 (equality fails)",
        bez == 1 and DD == 0 and bnd == 1, f"MV+NU={bez}, D_Delta={DD}")
# below bound: dM = -g, dN arbitrary |.|<=g: D = 1-g, invertible, closed loop C=0 with plant (N+dN)/(1-g) stable
g = sp.Rational(99, 100)
DD2 = sp.simplify((Mx - g) * Vx + (Nx + g * (s - 2) / (s + 2)) * Ux)
c.check("exact: same example at gamma=0.99 gives D_Delta = 1/100 != 0 (invertible in RH_inf)", DD2 == sp.Rational(1, 100),
        f"D_Delta={DD2}")

# second exact case where the bound is tight with both U,V nonzero: N=M=1/2... use constants
# M=1, N=1, V=1/2, U=1/2 -> MV+NU=1, bound=1. dM=dN=-1 (gamma=1) -> D=0. gamma<1 -> D=1-gamma>0 worst case.
Mc, Nc, Uc, Vc = 1, 1, sp.Rational(1, 2), sp.Rational(1, 2)
gs = [sp.Rational(k, 100) for k in range(0, 100)]
worst_D = min(abs(1 + sm * gg * Vc + sn * gg * Uc) for gg in gs for sm in (-1, 1) for sn in (-1, 1))
c.check("exact constant example (U=V=1/2): |D_Delta|>=1-gamma>0 for all gamma<1, =0 at gamma=1",
        worst_D == sp.Rational(1, 100) and (1 - 1 * Vc - 1 * Uc) == 0 and Mc * Vc + Nc * Uc == 1,
        f"min|D| over gamma<1 grid={worst_D}")

# ---------------------------------------------------------------- 4. units/scaling: (N,M,U,V)->(kN,kM,U/k,V/k) keeps C,P
F = random_system()
LU, LV, acl = UV(F)
nU, _ = hinf(LU, acl, w)
nV, _ = hinf(LV, acl, w)
k = 3.7
b1, b2 = 1 / (nU + nV), 1 / (nU / k + nV / k)
# perturbation scaled by k on the scaled system must be equivalent: char poly roots identical
gN, hN = rand_pert(0.9 * b1)
gM, hM = rand_pert(0.9 * b1)
chiA, _, _ = char_poly(F, gN, hN, gM, hM)
F2 = dict(F)
F2["a"], F2["b"] = F["a"] * k, F["b"] * k
F2["x0"], F2["y0"] = F["x0"] / k, F["y0"] / k
chiB, _, _ = char_poly(F2, gN * k, hN, gM * k, hM)
rA = np.sort_complex(np.roots(trim(chiA)))
rB = np.sort_complex(np.roots(trim(chiB)))
c.check("units: scaling factors by k scales the bound by k and the scaled perturbation has the same poles",
        abs(b2 / b1 - k) < 1e-9 and len(rA) == len(rB) and np.max(np.abs(rA - rB)) < 1e-6 and np.max(rA.real) < 0,
        f"b2/b1={b2 / b1:.6f}, max root diff={np.max(np.abs(rA - rB)):.1e}")

c.finish()
