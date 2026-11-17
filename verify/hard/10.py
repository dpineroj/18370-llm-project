"""Verify 1.10.hard: ||TW|| + ||TV|| + ||TWV|| < 1 is sufficient for robust internal stability of P(1+W D1), C(1+V D2)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.10.hard")
rng = np.random.default_rng(1010)
W_GRID = np.concatenate(([0.0], np.logspace(-4, 7, 100_000)))
JW = 1j * W_GRID
pm, pa = np.polymul, np.polyadd

# ---------------- symbolic identities (SISO, commuting symbols) ----------------
p, cc, w, v, d1, d2 = sp.symbols("P C W V Delta1 Delta2")
A = 1 + w * d1
B = 1 + v * d2
S = 1 / (1 + p * cc)
T = p * cc / (1 + p * cc)
E = w * d1 + v * d2 + w * v * d1 * d2
D = 1 + T * E
PD, CD = p * A, cc * B
SD = 1 / (1 + PD * CD)
ok_id = [
    sp.simplify(sp.expand(A * B - 1) - E) == 0,
    sp.simplify((1 + PD * CD) - (1 + p * cc) * D) == 0,
    sp.simplify(SD - S / D) == 0,
    sp.simplify(PD * SD - p * S * A / D) == 0,
    sp.simplify(CD * SD - cc * S * B / D) == 0,
    sp.simplify(PD * CD * SD - T * A * B / D) == 0,
]
c.check("symbolic: E=AB-1, 1+PdCd=(1+PC)D and the four perturbed maps match claimed factorizations", all(ok_id), f"{ok_id}")


def ev(num, den, jw=JW):
    return np.polyval(num, jw) / np.polyval(den, jw)


def hinf(num, den):
    """Grid peak followed by a bounded local refinement in log-frequency."""
    mag = np.abs(ev(num, den))
    i = int(np.argmax(mag))
    best = float(mag[i])
    if 1 <= i < len(W_GRID) - 1:
        lo, hi = np.log10(max(W_GRID[i - 1], 1e-12)), np.log10(W_GRID[i + 1])
        r = minimize_scalar(lambda x: -abs(ev(num, den, 1j * 10 ** x)), bounds=(lo, hi), method="bounded",
                            options={"xatol": 1e-12})
        best = max(best, -float(r.fun))
    return best, float(W_GRID[i])


def rand_tf(order_den, allow_unstable, biproper):
    poles = []
    while len(poles) < order_den:
        if order_den - len(poles) >= 2 and rng.random() < 0.3:
            re = rng.uniform(-4, 1.5 if allow_unstable else -0.2)
            im = rng.uniform(0.2, 4)
            poles += [complex(re, im), complex(re, -im)]
        else:
            poles.append(rng.uniform(0.05, 2.0) if (allow_unstable and not poles) else rng.uniform(-5, -0.1))
    den = np.atleast_1d(np.real(np.poly(poles))).astype(float)
    nz = order_den if (biproper or order_den == 0) else rng.integers(0, order_den)
    num = np.real(np.poly(rng.uniform(-5, 5, nz))) if nz > 0 else np.array([1.0])
    num = num * rng.uniform(0.3, 5) * rng.choice([-1, 1])
    return num, den


def hurwitz(poly):
    poly = np.trim_zeros(np.asarray(poly, float), "f")
    if len(poly) <= 1:
        return True, -np.inf
    m = float(np.max(np.roots(poly).real))
    return m < 0, m


def allpass_with_phase(phi, wstar):
    """Unit-modulus real-rational Delta with angle phi at s=j*wstar: sigma*(s-b)/(s+b)."""
    phi = np.mod(phi, 2 * np.pi)
    sigma = 1.0
    if phi >= np.pi:
        sigma, phi = -1.0, phi - np.pi
    phi = min(max(phi, 1e-6), np.pi - 1e-6)
    b = max(wstar, 1e-6) / np.tan((np.pi - phi) / 2)
    return sigma * np.array([1.0, -b]), np.array([1.0, b])


def random_delta():
    k = rng.integers(4)
    sg = rng.choice([-1.0, 1.0])
    b = 10 ** rng.uniform(-2, 2)
    if k == 0:
        return np.array([sg]), np.array([1.0])
    if k == 1:
        return sg * np.array([1.0, -b]), np.array([1.0, b])
    if k == 2:
        return np.array([sg * b]), np.array([1.0, b])
    # second-order all-pass (norm exactly 1)
    z = rng.uniform(0.1, 0.9)
    return sg * np.array([1.0, -2 * z * b, b * b]), np.array([1.0, 2 * z * b, b * b])


n_inst = n_unst = n_tests = 0
fail_stab, fail_TE, fail_D, fail_cons, skipped = [], [], [], [], 0
sums = []
while n_inst < 120:
    allow_unst = rng.random() < 0.5
    nP, dP = rand_tf(rng.integers(1, 3), allow_unst, rng.random() < 0.3)
    nC, dC = rand_tf(rng.integers(0, 2), False, rng.random() < 0.5)
    chi0 = pa(pm(nP, nC), pm(dP, dC))
    if not hurwitz(chi0)[0]:
        continue
    nT, dT = pm(nP, nC), chi0
    # uncertainty weights (stable proper), possibly zero
    nW, dW = rand_tf(rng.integers(0, 2), False, rng.random() < 0.5)
    nV, dV = rand_tf(rng.integers(0, 2), False, rng.random() < 0.5)
    zW, zV = rng.random() < 0.1, rng.random() < 0.1
    Tg, Wg0, Vg0 = ev(nT, dT), ev(nW, dW), ev(nV, dV)  # grid values, used only to pick the scaling
    tw0 = float(np.max(np.abs(Tg * Wg0)))
    tv0 = float(np.max(np.abs(Tg * Vg0)))
    twv0 = float(np.max(np.abs(Tg * Wg0 * Vg0)))
    tau = 1 - 10 ** rng.uniform(-3, -0.3)
    r = 10 ** rng.uniform(-1.5, 1.5)
    if zW:
        alpha, beta = 0.0, tau / tv0
    elif zV:
        alpha, beta = tau / tw0, 0.0
    else:
        qa, qb = r * twv0, tw0 + r * tv0
        alpha = (-qb + np.sqrt(qb * qb + 4 * qa * tau)) / (2 * qa)
        beta = r * alpha
    nW, nV = alpha * nW, beta * nV
    tw, wstar_w = hinf(pm(nT, nW), pm(dT, dW))
    tv, wstar_v = hinf(pm(nT, nV), pm(dT, dV))
    twv = hinf(pm(pm(nT, nW), nV), pm(pm(dT, dW), dV))[0]
    ssum = tw + tv + twv
    if not ssum < 1:
        skipped += 1
        continue
    n_inst += 1
    sums.append(ssum)
    n_unst += int(np.max(np.roots(dP).real) >= 0)
    # conservative bound implies main bound
    nTinf = hinf(nT, dT)[0]
    nWinf = hinf(nW, dW)[0] if not zW else 0.0
    nVinf = hinf(nV, dV)[0] if not zV else 0.0
    if nTinf * (nWinf + nVinf + nWinf * nVinf) < ssum - 1e-9:
        fail_cons.append(n_inst)
    # deltas: adversarial phase-aligned all-pass pair, +-1 constants, random
    Tj = ev(nT, dT, 1j * wstar_w)
    Wj = ev(nW, dW, 1j * wstar_w) if not zW else 1.0
    Vj = ev(nV, dV, 1j * wstar_w) if not zV else 1.0
    deltas = [
        (allpass_with_phase(np.pi - np.angle(Tj * Wj), wstar_w), allpass_with_phase(np.pi - np.angle(Tj * Vj), wstar_w)),
        ((np.array([1.0]), np.array([1.0])), (np.array([1.0]), np.array([1.0]))),
        ((np.array([-1.0]), np.array([1.0])), (np.array([-1.0]), np.array([1.0]))),
        (random_delta(), random_delta()),
        (random_delta(), random_delta()),
    ]
    Wg, Vg = alpha * Wg0, beta * Vg0
    for (n1, d1_), (n2, d2_) in deltas:
        n_tests += 1
        numA, denA = pa(pm(dW, d1_), pm(nW, n1)), pm(dW, d1_)
        numB, denB = pa(pm(dV, d2_), pm(nV, n2)), pm(dV, d2_)
        chi = pa(pm(pm(nP, numA), pm(nC, numB)), pm(pm(dP, denA), pm(dC, denB)))
        ok, m = hurwitz(chi)
        if not ok:
            fail_stab.append((n_inst, m))
        TE = Tg * ((1 + Wg * ev(n1, d1_)) * (1 + Vg * ev(n2, d2_)) - 1)
        if np.max(np.abs(TE)) > ssum + 1e-9:
            fail_TE.append(n_inst)
        if np.min(np.abs(1 + TE)) < 1 - ssum - 1e-9:
            fail_D.append(n_inst)

c.check("random instances generated: >=120 valid, >=35 with unstable P, sums biased near 1",
        n_inst >= 120 and n_unst >= 35 and max(sums) > 0.99,
        f"inst={n_inst}, unstableP={n_unst}, tests={n_tests}, max sum={max(sums):.5f}, skipped={skipped}")
c.check("every perturbed closed loop (char. poly of P_D, C_D) is Hurwitz when condition < 1",
        len(fail_stab) == 0, f"{len(fail_stab)} failures of {n_tests}: {fail_stab[:5]}")
c.check("||T E||_inf (grid) <= ||TW||+||TV||+||TWV|| for every tested Delta pair",
        len(fail_TE) == 0, f"{len(fail_TE)} failures")
c.check("min_w |1 + T E(jw)| >= 1 - (sum) > 0 (D has no imaginary-axis zeros)",
        len(fail_D) == 0, f"{len(fail_D)} failures")
c.check("conservative bound ||T||(||W||+||V||+||W||||V||) >= main sum (so it also suffices)",
        len(fail_cons) == 0, f"{len(fail_cons)} failures")

# ---------------- limiting case V = 0: condition reduces to ||TW|| < 1, which is sharp ----------------
# P = 1/(s-1) (unstable), C = 4 -> T = 4/(s+3); W = k (s+1)/(s+10)
nP, dP, nC, dC = np.array([1.0]), np.array([1.0, -1.0]), np.array([4.0]), np.array([1.0])
nT, dT = pm(nP, nC), pa(pm(nP, nC), pm(dP, dC))
nW0, dW = np.array([1.0, 1.0]), np.array([1.0, 10.0])
tw1 = hinf(pm(nT, nW0), pm(dT, dW))[0]
kW = 1.05 / tw1
nW = kW * nW0
tw, ws = hinf(pm(nT, nW), pm(dT, dW))
Tj, Wj = ev(nT, dT, 1j * ws), ev(nW, dW, 1j * ws)
nA, dA = allpass_with_phase(np.pi - np.angle(Tj * Wj), ws)
kap = 1.0 / abs(Tj * Wj) * 1.01  # still < 1 since |TW| = 1.05
n1 = kap * nA
numA, denA = pa(pm(dW, dA), pm(nW, n1)), pm(dW, dA)
chi_bad = pa(pm(pm(nP, numA), nC), pm(pm(dP, denA), dC))
okb, mb = hurwitz(chi_bad)
c.check("V=0, ||TW||=1.05: an admissible Delta1 (norm<1) destabilizes -> TW term cannot be relaxed",
        (kap < 1) and (not okb), f"||TW||={tw:.4f}, ||Delta1||={kap:.4f}, max Re root={mb:.4g}")
# same plant with ||TW|| = 0.95: worst-phase Delta1 of unit norm keeps stability
nW = (0.95 / tw1) * nW0
tw, ws = hinf(pm(nT, nW), pm(dT, dW))
Tj, Wj = ev(nT, dT, 1j * ws), ev(nW, dW, 1j * ws)
nA, dA = allpass_with_phase(np.pi - np.angle(Tj * Wj), ws)
numA, denA = pa(pm(dW, dA), pm(nW, nA)), pm(dW, dA)
okg, mg = hurwitz(pa(pm(pm(nP, numA), nC), pm(pm(dP, denA), dC)))
c.check("V=0, ||TW||=0.95 with unstable P: worst-phase unit all-pass Delta1 is stabilized",
        okg, f"||TW||={tw:.4f}, max Re root={mg:.4g}")

# W = V = 0 limit: D = 1, perturbed loop equals nominal (times stable Delta denominators)
(n1z, d1z), (n2z, d2z) = random_delta(), random_delta()
numA, denA = pa(pm([1.0], d1z), pm([0.0], n1z)), pm([1.0], d1z)
numB, denB = pa(pm([1.0], d2z), pm([0.0], n2z)), pm([1.0], d2z)
chi_z = pa(pm(pm(nP, numA), pm(nC, numB)), pm(pm(dP, denA), pm(dC, denB)))
ref_z = pm(dT, pm(d1z, d2z))
c.check("W=V=0 limit: perturbed char poly = nominal x stable Delta denominators, Hurwitz",
        np.allclose(np.trim_zeros(chi_z, "f"), ref_z) and hurwitz(chi_z)[0], f"roots {np.roots(chi_z)}")

# cross term matters for the norm bound: P=1, C=1 -> T=1/2; W=V=0.6, Delta1=Delta2=1
Tc = ev(np.array([1.0]), np.array([2.0]))
TEc = np.max(np.abs(Tc * ((1 + 0.6) * (1 + 0.6) - 1)))
TWc = np.max(np.abs(Tc * 0.6))
c.check("cross term needed: ||TE|| can exceed ||TW||+||TV|| (so dropping ||TWV|| would be unjustified)",
        TEc > 2 * TWc + 1e-12, f"||TE||={TEc:.4f}, ||TW||+||TV||={2 * TWc:.4f}")


# Dimension sanity: frequency scaling s -> s/kf leaves all H-inf norms (dimensionless) unchanged
num, den = pm(nT, nW), pm(dT, dW)
kf = 13.7


def scale(poly, k):
    deg = len(poly) - 1
    return np.array([cf * k ** (-(deg - i)) for i, cf in enumerate(poly)])
n_a = hinf(num, den)[0]
n_b = hinf(scale(num, kf), scale(den, kf))[0]
c.check("units: frequency rescaling leaves ||TW||_inf invariant (condition dimensionless)",
        abs(n_a - n_b) < 1e-6 * n_a, f"{n_a:.8f} vs {n_b:.8f}")

c.finish()
