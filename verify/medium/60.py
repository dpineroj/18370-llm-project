"""Verify 1.60.medium: F = (m s^2+c s+k)/(m (s+w0)^2), w0=sqrt(k/m), gives PF = 1/(m (s+w0)^2) (zeta=1)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import signal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.60.medium")
rng = np.random.default_rng(60)

s, t = sp.symbols("s t")
m, cc, k, wf = sp.symbols("m c k omega_f", positive=True)
w0 = sp.sqrt(k / m)
P = 1 / (m * s**2 + cc * s + k)
F = (m * s**2 + cc * s + k) / (m * (s + w0) ** 2)
Fgen = wf**2 * (m * s**2 + cc * s + k) / (k * (s + wf) ** 2)

# ---------------- 1. symbolic PF ----------------
PF = sp.cancel(sp.together(P * F))
c.check(
    "PF simplifies exactly to 1/(m (s+w0)^2)",
    sp.simplify(PF - 1 / (m * (s + w0) ** 2)) == 0,
    f"PF={sp.factor(PF)}",
)

# damping: read zeta from monic denominator s^2 + 2 zeta wn s + wn^2 (independent coefficient match)
num_pf, den_pf = sp.fraction(sp.factor(PF))
den_poly = sp.Poly(sp.expand(den_pf), s)
a2, a1, a0 = den_poly.all_coeffs()
wn = sp.sqrt(a0 / a2)
zeta = sp.simplify(a1 / a2 / (2 * wn))
c.check("damping ratio of PF equals 1 exactly", sp.simplify(zeta - 1) == 0, f"zeta={zeta}, wn={sp.simplify(wn)}")
c.check("natural frequency of PF equals sqrt(k/m)", sp.simplify(wn - w0) == 0, f"wn={sp.simplify(wn)}")
disc = sp.simplify(a1**2 - 4 * a2 * a0)
c.check("PF denominator discriminant = 0 (repeated real pole)", disc == 0, f"disc={disc}")
c.check(
    "PF static gain = 1/k = P(0)",
    sp.simplify(PF.subs(s, 0) - 1 / k) == 0 and sp.simplify(P.subs(s, 0) - 1 / k) == 0,
    f"PF(0)={sp.simplify(PF.subs(s, 0))}",
)

# ---------------- 2. properties of F ----------------
nF, dF = sp.fraction(sp.together(F))
degn = sp.Poly(nF, s).degree()
degd = sp.Poly(sp.expand(dF), s).degree()
c.check("F biproper (deg num = deg den = 2)", degn == 2 and degd == 2, f"deg num={degn}, deg den={degd}")
c.check("F(0) = 1", sp.simplify(F.subs(s, 0) - 1) == 0, f"F(0)={sp.simplify(F.subs(s, 0))}")
c.check(
    "F(inf) = 1 (high-frequency gain of biproper F)",
    sp.limit(F, s, sp.oo) == 1,
    f"{sp.limit(F, s, sp.oo)}",
)
poles_F = sp.roots(sp.Poly(sp.expand(dF), s))
c.check(
    "F poles: double pole at -w0 < 0",
    poles_F == {-w0: 2} or (len(poles_F) == 1 and sp.simplify(list(poles_F)[0] + w0) == 0 and list(poles_F.values())[0] == 2),
    f"{poles_F}",
)

# ---------------- 3. random instances: numeric polynomial product without cancellation ----------------
worst_freq = 0.0
worst_step = 0.0
worst_mono = 0.0
worst_overshoot = 0.0
bad_stab = 0
ok_count = 0
w = np.logspace(-4, 4, 100000)
for i in range(300):
    # bias some samples toward edge cases (very light / very heavy damping, extreme ratios)
    mv = 10 ** rng.uniform(-2, 2)
    kv = 10 ** rng.uniform(-2, 2)
    if i % 3 == 0:
        cv = 10 ** rng.uniform(-6, -3) * np.sqrt(mv * kv)  # nearly undamped plant
    elif i % 3 == 1:
        cv = 10 ** rng.uniform(1, 3) * np.sqrt(mv * kv)  # heavily overdamped plant
    else:
        cv = 10 ** rng.uniform(-2, 2)
    w0v = np.sqrt(kv / mv)
    Pn, Pd = np.array([1.0]), np.array([mv, cv, kv])
    Fn, Fd = np.array([mv, cv, kv]), mv * np.array([1.0, 2 * w0v, w0v**2])
    # stability of F and of the cancelled plant poles
    if np.any(np.roots(Fd).real >= 0) or np.any(np.roots(Fn).real >= 0):
        bad_stab += 1
    # frequency response of product vs claim on a dense grid (scaled by w0)
    ww = w * w0v
    jw = 1j * ww
    prod = np.polyval(Pn, jw) / np.polyval(Pd, jw) * np.polyval(Fn, jw) / np.polyval(Fd, jw)
    claim = 1 / (mv * (jw + w0v) ** 2)
    worst_freq = max(worst_freq, np.max(np.abs(prod - claim) / np.abs(claim)))
    if i < 60:
        # step response of the uncancelled 4th-order product vs claimed closed-form y(t)
        num = np.polymul(Pn, Fn)
        den = np.polymul(Pd, Fd)
        T = np.linspace(0, 15 / w0v, 3001)
        A, B, C, D = signal.tf2ss(num, den)
        _, yy, _ = signal.lsim((A, B, C, D), np.ones_like(T), T)
        yc = (1 / kv) * (1 - (1 + w0v * T) * np.exp(-w0v * T))
        worst_step = max(worst_step, np.max(np.abs(yy - yc)) * kv)
        dy = np.diff(yc)
        worst_mono = min(worst_mono, dy.min() * kv)
        worst_overshoot = max(worst_overshoot, (yy.max() - 1 / kv) * kv)
    ok_count += 1
c.check("300 random (m,c,k): F zeros and poles all in open LHP", bad_stab == 0, f"bad={bad_stab}/{ok_count}")
c.check("300 random (m,c,k): P(jw)F(jw) = 1/(m(jw+w0)^2) on 1e5-pt grid", worst_freq < 1e-6, f"max rel err={worst_freq:.2e}")
c.check("60 random (m,c,k): simulated step of uncancelled P*F matches claimed y(t)", worst_step < 1e-4, f"max err*k={worst_step:.2e}")
c.check("claimed y(t) monotone nondecreasing", worst_mono >= -1e-15, f"min dy*k={worst_mono:.2e}")
c.check("no overshoot above 1/k in simulated step", worst_overshoot < 1e-4, f"max overshoot*k={worst_overshoot:.2e}")

# exact Laplace transform of claimed y(t) must equal PF(s)/s (parametrize by a = w0 > 0, m = k/a^2)
a = sp.symbols("a", positive=True)
y_claim = (1 / k) * (1 - (1 + a * t) * sp.exp(-a * t))
Y = sp.laplace_transform(y_claim, t, s, noconds=True)
target = (PF / s).subs(m, k / a**2)
c.check(
    "exact Laplace transform of claimed y(t) equals PF(s)/s",
    sp.simplify(Y - target) == 0,
    f"L[y]={sp.factor(Y)}, PF/s={sp.factor(target)}",
)

# ---------------- 4. general omega_f family ----------------
PFg = sp.cancel(sp.together(P * Fgen))
dg = sp.Poly(sp.expand(sp.fraction(sp.factor(PFg))[1]), s)
b2, b1, b0 = dg.all_coeffs()
c.check(
    "general family: PF = wf^2/(k (s+wf)^2), zeta=1, F(0)=1, PF(0)=1/k",
    sp.simplify(PFg - wf**2 / (k * (s + wf) ** 2)) == 0
    and sp.simplify(b1**2 - 4 * b2 * b0) == 0
    and sp.simplify(Fgen.subs(s, 0) - 1) == 0,
    f"PFg={sp.factor(PFg)}",
)
c.check(
    "headline answer is the wf = w0 member of the family",
    sp.simplify(Fgen.subs(wf, w0) - F) == 0,
    "",
)

# ---------------- 5. limiting cases ----------------
# c -> 0: plant undamped; F still yields PF = 1/(m(s+w0)^2) (cancels imaginary-axis poles -> only nominally)
c.check(
    "limit c=0: PF still 1/(m(s+w0)^2) (but zeros on jw-axis)",
    sp.simplify((P * F).subs(cc, 0) - 1 / (m * (s + w0) ** 2)) == 0,
    "",
)
# c = 2 sqrt(km): plant already critically damped -> F == 1
c.check(
    "limit c = 2 sqrt(km) (plant already critically damped): F = 1",
    sp.simplify(F.subs(cc, 2 * sp.sqrt(k * m)) - 1) == 0,
    f"F={sp.simplify(F.subs(cc, 2 * sp.sqrt(k * m)))}",
)

# ---------------- 6. units ----------------
# m [kg], c [N s/m], k [N/m]; s [1/s]. Each term of m s^2+c s+k must be N/m; F dimensionless; PF in m/N.
kg, N_, M_, sec = sp.symbols("kg N m_ s_", positive=True)
N_def = kg * M_ / sec**2
um, uc, uk, us = kg, N_def * sec / M_, N_def / M_, 1 / sec
terms = [um * us**2, uc * us, uk]
c.check(
    "units: m s^2, c s, k all N/m; w0 in 1/s; F dimensionless",
    all(sp.simplify(tm / uk) == 1 for tm in terms)
    and sp.simplify(sp.sqrt(uk / um) / us) == 1
    and sp.simplify((uk) / (um * us**2)) == 1,
    "",
)

c.finish()
