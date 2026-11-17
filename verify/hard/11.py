"""Verify 1.11.hard: H = W2*P*S is the nominal TF seen by Delta; ||H||_inf < 1 => internal stability for all admissible Delta."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.11.hard")
rng = np.random.default_rng(1112)
W = np.logspace(-4, 4, 100_001)
JW = 1j * W


def pm(*ps):
    out = np.array([1.0])
    for p in ps:
        out = np.polymul(out, p)
    return out


def pa(a, b):
    return np.polyadd(a, b)


def hinf(num, den):
    return float(np.max(np.abs(np.polyval(num, JW) / np.polyval(den, JW))))


def is_hurwitz(p, tol=1e-9):
    p = np.trim_zeros(np.asarray(p, float), "f")
    if len(p) <= 1:
        return True
    return bool(np.max(np.roots(p).real) < -tol)


def char_poly_pert(nP, dP, nC, dC, nW, dW, nD, dD):
    """Characteristic polynomial of the loop P_Delta--C, built directly from P_Delta = P/(1+Delta W2 P).
    P_Delta = nP dD dW / (dP dD dW + nD nW nP); loop: num(P_D) nC + den(P_D) dC.
    (Common factors of num/den of P_Delta can only be stable, so Hurwitz <=> internally stable.)"""
    numPD = pm(nP, dD, dW)
    denPD = pa(pm(dP, dD, dW), pm(nD, nW, nP))
    return pa(pm(numPD, nC), pm(denPD, dC))


# ---------------------------------------------------------------- 1. exact symbolic identities
s = sp.symbols("s")
Pp, Cc, Wd, Dl = sp.symbols("P C W Delta")
A = 1 + Dl * Wd * Pp
S = 1 / (1 + Pp * Cc)
H = Wd * Pp * S
D = 1 + Dl * H
PD = Pp / A
SD = 1 / (1 + PD * Cc)
ids = {
    "A+PC=(1+PC)D": sp.simplify(A + Pp * Cc - (1 + Pp * Cc) * D),
    "S_D=ASD^-1": sp.simplify(SD - A * S / D),
    "P_D S_D=PSD^-1": sp.simplify(PD * SD - Pp * S / D),
    "C S_D=CASD^-1": sp.simplify(Cc * SD - Cc * A * S / D),
    "T_D=TD^-1": sp.simplify(PD * Cc * SD - Pp * Cc * S / D),
}
c.check("exact sympy identities for A+PC and all four perturbed Gang-of-Four maps",
        all(v == 0 for v in ids.values()), str(ids))

# ---------------------------------------------------------------- 2. TF seen by Delta from LFT
# Loop: y = P(u - w), u = -C y, z = W2 y, w = Delta z. Transfer w -> z with Delta removed.
y, u, z, w = sp.symbols("y u z w")
sol = sp.solve([y - Pp * (u - w), u + Cc * y, z - Wd * y], [y, u, z], dict=True)[0]
Mzw = sp.simplify(sol[z] / w)
c.check("LFT w->z computed by solving loop equations equals -W2 P S (|.| = |W2 P S|)",
        sp.simplify(Mzw + Wd * Pp / (1 + Pp * Cc)) == 0, f"M_zw = {Mzw}")
# confirm the loop closed with w = Delta z reproduces P_Delta
sol2 = sp.solve([y - Pp * (u - Dl * Wd * y)], [y], dict=True)[0]
c.check("closing w=Delta z around P gives P/(1+Delta W2 P)",
        sp.simplify(sol2[y] / u - Pp / (1 + Dl * Wd * Pp)) == 0, str(sp.simplify(sol2[y] / u)))
# wrong candidates are NOT the map seen by Delta
c.check("candidates W2*T and W2*S differ from the true LFT map (claim is not ambiguous)",
        sp.simplify(Mzw + Wd * Pp * Cc / (1 + Pp * Cc)) != 0 and sp.simplify(Mzw + Wd / (1 + Pp * Cc)) != 0,
        "")

# ---------------------------------------------------------------- 3. random instances
def rand_stable_poly(n):
    roots = []
    while len(roots) < n:
        if n - len(roots) >= 2 and rng.random() < 0.4:
            a, b = rng.uniform(0.05, 5), rng.uniform(0.1, 10)
            roots += [-a + 1j * b, -a - 1j * b]
        else:
            roots.append(-rng.uniform(0.05, 10))
    return np.atleast_1d(np.real(np.poly(roots))).astype(float)


def rand_delta(kind):
    """Stable proper Delta with ||Delta||_inf <= 1 (exactly 1 for all-pass/gain kinds)."""
    if kind == 0:
        g = rng.choice([-1.0, 1.0])
        return np.array([g]), np.array([1.0])
    if kind == 1:  # +-all-pass, norm exactly 1
        a = rng.uniform(0.01, 50)
        g = rng.choice([-1.0, 1.0])
        return g * np.array([-1.0, a]), np.array([1.0, a])
    if kind == 2:  # second-order all-pass
        d = rand_stable_poly(2)
        nd = d * np.array([1, -1, 1])
        return rng.choice([-1.0, 1.0]) * nd, d
    # random stable proper, scaled to norm 0.98 (grid) -> safely <= 1
    k = rng.integers(1, 3)
    d = rand_stable_poly(k)
    n = rng.normal(size=k + 1)
    nrm = hinf(n, d)
    return 0.98 * n / nrm, d


n_inst = 0
n_fail = 0
n_unstableA = 0
n_unstableP = 0
worst = ""
max_peak_gap = 0.0
for trial in range(260):
    # plant: stable or with one unstable pole
    unstable = trial % 3 == 0
    nPdeg = rng.integers(0, 2)
    if unstable:
        p_un = rng.uniform(0.2, 3)
        dP = pm(np.array([1.0, -p_un]), rand_stable_poly(rng.integers(0, 2)))
        # W2 cancels unstable pole so W2 P is stable strictly proper
        dW = rand_stable_poly(1)
        nW = np.array([1.0, -p_un])
    else:
        dP = rand_stable_poly(rng.integers(1, 3))
        dW = rand_stable_poly(rng.integers(0, 2))
        nW = rng.normal(size=len(dW))
    nP = rng.normal(size=min(nPdeg, len(dP) - 1) + 1)
    if len(nP) >= len(dP):
        nP = nP[-(len(dP) - 1):]
    # random controller, keep only nominally stabilizing ones
    dC = np.array([1.0, rng.uniform(0.0, 5)]) if rng.random() < 0.7 else np.array([1.0])
    nC = rng.normal(scale=3, size=len(dC))
    chi0 = pa(pm(nP, nC), pm(dP, dC))
    if not is_hurwitz(chi0):
        continue
    # W2 P strictly proper stable?
    nWP, dWP = pm(nW, nP), pm(dW, dP)
    # cancel unstable root symbolic-free: for unstable case remove factor (s-p) exactly
    if unstable:
        nWP_red = nP.copy()
        dWP_red = pm(dW, np.polydiv(dP, np.array([1.0, -p_un]))[0])
    else:
        nWP_red, dWP_red = nWP, dWP
    if len(np.trim_zeros(nWP_red, "f")) >= len(dWP_red) or not is_hurwitz(dWP_red):
        continue
    # H = W2 P S = nWP dC / (dWP_red * chi0 / dP ... ) -> evaluate on grid directly
    Pj = np.polyval(nP, JW) / np.polyval(dP, JW)
    Cj = np.polyval(nC, JW) / np.polyval(dC, JW)
    Wj = np.polyval(nW, JW) / np.polyval(dW, JW)
    Hj = Wj * Pj / (1 + Pj * Cj)
    hn = float(np.max(np.abs(Hj)))
    if hn < 1e-6:
        continue
    target = [0.95, 0.99, 0.6][trial % 3]
    scale = target / hn
    nWs = nW * scale
    for kind in range(4):
        for _ in range(2):
            nD, dD = rand_delta(kind)
            chi = char_poly_pert(nP, dP, nC, dC, nWs, dW, nD, dD)
            n_inst += 1
            ok = is_hurwitz(chi, tol=1e-9)
            if not ok:
                n_fail += 1
                worst = f"trial {trial} kind {kind} maxRe={np.max(np.roots(chi).real):.3g}"
            # track cases where A^{-1} or P_Delta are unstable (claim says not needed)
            Apoly = pa(pm(dD, dW, dP), pm(nD, nWs, nP))
            if not is_hurwitz(Apoly, tol=0):
                n_unstableP += 1
c.check("random instances (stable & unstable P, ||H||=0.6/0.95/0.99, gain/all-pass/random Delta): "
        "perturbed loop internally stable", n_inst >= 600 and n_fail == 0,
        f"{n_inst} loops, {n_fail} unstable {worst}; {n_unstableP} had unstable P_Delta denominator")

# ---------------------------------------------------------------- 4. A^{-1} / P_Delta unstable but loop stable
# P = 4/(s+1), W2 = 1, C = k=2: H = 4/(s+9), ||H|| = 4/9 < 1; Delta = -1 -> P_Delta = 4/(s-3) unstable.
nP, dP, nC, dC, nW, dW = np.array([4.0]), np.array([1.0, 1]), np.array([2.0]), np.array([1.0]), np.array([1.0]), np.array([1.0])
Hn = hinf(pm(nW, nP, dC), pa(pm(dP, dC), pm(nP, nC)))
chi = char_poly_pert(nP, dP, nC, dC, nW, dW, np.array([-1.0]), np.array([1.0]))
A_roots = np.roots(pa(dP, -1 * nP))
c.check("example with unstable A^{-1} (P_Delta=4/(s-3)) still stabilized when ||H||<1",
        Hn < 1 and np.max(A_roots.real) > 0 and is_hurwitz(chi),
        f"||H||={Hn:.4f}, zero of A at {A_roots}, closed-loop roots {np.roots(chi)}")
c.check("random sweep also contained cases with unstable perturbed plant", n_unstableP > 0,
        f"{n_unstableP} cases")

# ---------------------------------------------------------------- 5. tightness: ||H|| > 1 -> destabilizing Delta of norm <= 1
# Constructed from H(j w0); if H were not the map seen by Delta this construction would not put a loop pole on jR.
def destab_delta(Hval, w0):
    """Real-rational Delta = g (a - s)/(a + s), |Delta|=1/|H(jw0)|, Delta(jw0) = -1/H(jw0)."""
    target = -1.0 / Hval
    mag, ph = abs(target), np.angle(target)
    # all-pass phase -2 atan(w0/a) in (-pi, 0); sign flip adds pi
    for g in (1.0, -1.0):
        need = ph - (0 if g > 0 else np.pi)
        need = (need + np.pi) % (2 * np.pi) - np.pi  # in (-pi, pi]
        if -np.pi < need < 0:
            a = w0 / np.tan(-need / 2)
            return g * mag * np.array([-1.0, a]), np.array([1.0, a])
    return np.array([mag * np.sign(np.real(target))]), np.array([1.0])


nP, dP = np.array([1.0]), np.array([1.0, 1.0, 1.0])  # lightly damped-ish plant
nC, dC = np.array([0.5]), np.array([1.0])
nW, dW = np.array([1.0]), np.array([1.0])
Pj = np.polyval(nP, JW) / np.polyval(dP, JW)
Cj = np.polyval(nC, JW) / np.polyval(dC, JW)
Hj = Pj / (1 + Pj * Cj)
k0 = int(np.argmax(np.abs(Hj)))
scale = 1.05 / np.abs(Hj[k0])
nWs = nW * scale
nD, dD = destab_delta(Hj[k0] * scale, W[k0])
dn = float(np.max(np.abs(np.polyval(nD, JW) / np.polyval(dD, JW))))
chi = char_poly_pert(nP, dP, nC, dC, nWs, dW, nD, dD)
r = np.roots(chi)
on_axis = np.min(np.abs(r - 1j * W[k0]))
c.check("||H||=1.05: constructed Delta with ||Delta||=1/1.05<=1 puts closed-loop pole at j*w_peak (H is the exact map)",
        dn <= 1 and on_axis < 1e-4 and not is_hurwitz(chi), f"||Delta||={dn:.4f}, dist to j{W[k0]:.4f}: {on_axis:.2e}")
# same construction based on wrong candidate W2*T does NOT hit the axis
Tj = Pj * Cj / (1 + Pj * Cj)
nD2, dD2 = destab_delta(Tj[k0] * scale, W[k0])
r2 = np.roots(char_poly_pert(nP, dP, nC, dC, nWs, dW, nD2, dD2))
c.check("control: same construction from wrong candidate W2*T does not place a pole at j*w_peak",
        np.min(np.abs(r2 - 1j * W[k0])) > 1e-3, f"dist {np.min(np.abs(r2 - 1j * W[k0])):.3e}")

# ---------------------------------------------------------------- 6. limiting cases
# (a) W2 -> 0: H -> 0, D -> 1, perturbed loop = nominal
nP, dP, nC, dC = np.array([1.0]), np.array([1.0, -1.0]), np.array([3.0]), np.array([1.0])
chi_a = char_poly_pert(nP, dP, nC, dC, np.array([0.0]), np.array([1.0]), np.array([-1.0]), np.array([1.0]))
c.check("limit W2=0: perturbed char poly equals nominal (s+2)", np.allclose(np.trim_zeros(chi_a, "f"), [1, 2]),
        str(chi_a))
# (b) Delta = 0 for random point: S_D == S numerically
# (c) boundary ||H||=1 exactly: Delta = -1 constant with H(0)=1 gives pole at s=0 (strict inequality needed)
# P = 1/(s-1) unstable, C = 3 -> S = (s-1)/(s+2); W2 = 2(s-1)/(s+1)... choose W2 = 2/(s-1)*? keep W2P stable strictly proper:
# W2 = (s-1)/(s+1) * k ; W2 P S = k (s-1)/((s+1)(s+2)); |.| at 0 = k/2 and peak at w=0? check numerically.
nW, dW = np.array([1.0, -1.0]), np.array([1.0, 1.0])
Hj = (np.polyval(nW, JW) / np.polyval(dW, JW)) * (1 / (JW - 1)) / (1 + 3 / (JW - 1))
k = 1.0 / np.max(np.abs(Hj))
kmax = int(np.argmax(np.abs(Hj)))
# peak is at w=0 (H(0) = -k/2): use exact H(0) and the constant Delta = -1/H(0)
kk = sp.Integer(2)  # exact scaling: |H(0)| = k/2 = 1
H0 = sp.cancel(kk * (s - 1) / ((s + 1) * (s + 2))).subs(s, 0)
Dconst = -1 / H0
# exact characteristic polynomial (P=1/(s-1), W2=2(s-1)/(s+1), C=3, Delta const) via num(P_D) nC + den(P_D) dC:
numPD = (s + 1)
denPD = (s - 1) * (s + 1) + Dconst * kk * (s - 1)
chi_c = sp.Poly(sp.expand(numPD * 3 + denPD * 1), s)
roots_c = sp.roots(chi_c)
c.check("boundary ||H||=1 (unstable P): Delta=-1/H(0) (|Delta|=1) gives an exact closed-loop pole at s=0 -> strict '<1' needed",
        abs(np.max(np.abs(Hj)) * k - 1) < 1e-12 and abs(k - 2) < 1e-6 and abs(Dconst) == 1 and 0 in roots_c,
        f"grid peak at w={W[kmax]:.1e}, k={k:.6f}, Delta={Dconst}, roots={roots_c}")

# ---------------------------------------------------------------- 7. H strictly proper & stable for a concrete unstable-P case
Hs = sp.cancel((2 * (s - 1) / (s + 1)) * (1 / (s - 1)) / (1 + 3 / (s - 1)))
num, den = sp.fraction(Hs)
c.check("H strictly proper and stable even when P unstable (W2 P stable, S stable)",
        sp.degree(num, s) < sp.degree(den, s) and all(sp.re(r) < 0 for r in sp.roots(den, s)),
        f"H = {Hs}")

# ---------------------------------------------------------------- 8. small-gain bound on D^{-1} on a grid
nP, dP, nC, dC = np.array([2.0]), np.array([1.0, 3.0, 2.0]), np.array([1.0, 1.0]), np.array([1.0, 4.0])
Pj = np.polyval(nP, JW) / np.polyval(dP, JW)
Cj = np.polyval(nC, JW) / np.polyval(dC, JW)
Hj = Pj / (1 + Pj * Cj)
Hj = Hj * 0.9 / np.max(np.abs(Hj))
worst_ratio = 0.0
for _ in range(50):
    nD, dD = rand_delta(int(rng.integers(0, 4)))
    Dj = np.polyval(nD, JW) / np.polyval(dD, JW)
    worst_ratio = max(worst_ratio, float(np.max(np.abs(1 / (1 + Dj * Hj)))))
c.check("|D^{-1}(jw)| <= 1/(1-||Delta H||) = 10 for 50 random Delta (dimensionless bound)",
        worst_ratio <= 10 + 1e-9, f"max |D^-1| = {worst_ratio:.3f}")

c.finish()
