"""Verify 1.44.medium: for stable proper real-rational G and zero-state input A sin(wt), y(t) -> A|G(iw)| sin(wt + arg G(iw))."""

import pathlib
import sys
import time

import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.signal import tf2ss

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.44.medium")
rng = np.random.default_rng(44)
T0 = time.time()


# ---------------------------------------------------------------------------
# Independent "exact" simulator: augment the plant with an exosystem that
# generates sin(wt) and propagate with the matrix exponential.  No Laplace
# transforms, no residues, no partial fractions.
# ---------------------------------------------------------------------------
def exact_response(num, den, w, amp, times):
    """Zero-state output of num/den to amp*sin(w t), t >= 0, via exosystem + expm."""
    A, B, C, D = tf2ss(num, den)
    n = A.shape[0]
    M = np.zeros((n + 2, n + 2))
    M[:n, :n] = A
    M[:n, n] = amp * B[:, 0]          # u = amp * w1, w1 = sin(wt)
    M[n, n + 1] = w                   # w1' = w * w2
    M[n + 1, n] = -w                  # w2' = -w * w1
    z0 = np.zeros(n + 2)
    z0[n + 1] = 1.0                   # w1(0)=0, w2(0)=1 -> w1 = sin(wt)
    Cz = np.zeros(n + 2)
    Cz[:n] = C[0]
    Cz[n] = amp * D[0, 0]
    return np.array([Cz @ (expm(M * t) @ z0) for t in times])


def claimed(num, den, w, amp, t):
    g = np.polyval(num, 1j * w) / np.polyval(den, 1j * w)
    return amp * abs(g) * np.sin(w * t + np.angle(g)), g


def random_stable_G(rng, force_feedthrough=None, repeated=False, zero_at=None):
    poles = []
    ndeg = int(rng.integers(1, 5))
    while len(poles) < ndeg:
        if rng.random() < 0.5 and len(poles) <= ndeg - 2:
            re = -rng.uniform(0.2, 3.0)
            im = rng.uniform(0.1, 5.0)
            poles += [re + 1j * im, re - 1j * im]
        else:
            poles.append(-rng.uniform(0.2, 3.0))
    if repeated:
        p = -rng.uniform(0.3, 2.0)
        poles += [p, p, p]
    if zero_at is not None and len(poles) < 2:
        poles.append(-rng.uniform(0.2, 3.0))
    den = np.real(np.poly(poles))
    nd = len(poles)
    if zero_at is not None:
        zpoly = np.array([1.0, 0.0, zero_at ** 2])
        extra = int(rng.integers(0, nd - 1))          # 0 .. nd-2, keeps G proper
        num = np.polymul(zpoly, rng.normal(size=extra + 1))
    else:
        feed = force_feedthrough if force_feedthrough is not None else (rng.random() < 0.4)
        m = nd if feed else int(rng.integers(0, nd))
        num = rng.normal(size=m + 1)          # zeros anywhere, including RHP
    return num, den, np.array(poles)


# ---------------------------------------------------------------------------
# 1. Random falsification: hundreds of stable G, compare late-time exact output
#    to the claimed sinusoid; also check the opposite-phase alternative is worse.
# ---------------------------------------------------------------------------
n_trials = 240
worst_rel = 0.0
worst_y0 = 0.0
phase_discrim_ok = True
n_discrim = 0
n_feed = 0
for k in range(n_trials):
    num, den, poles = random_stable_G(rng, repeated=(k % 6 == 0))
    if len(num) == len(den):
        n_feed += 1
    sigma = min(-poles.real)
    w = float(np.exp(rng.uniform(np.log(0.05), np.log(20.0))))
    amp = float(rng.uniform(0.1, 5.0))
    Tlate = 45.0 / sigma + 10.0
    tt = Tlate + np.linspace(0, 2 * np.pi / w, 9)
    y = exact_response(num, den, w, amp, np.concatenate([[0.0], tt]))
    worst_y0 = max(worst_y0, abs(y[0]))
    ycl, g = claimed(num, den, w, amp, tt)
    scale = amp * (abs(g) + np.max(np.abs(num)) / max(abs(den[0]), 1e-12)) + 1e-12
    err = np.max(np.abs(y[1:] - ycl)) / scale
    worst_rel = max(worst_rel, err)
    phi = np.angle(g)
    if abs(g) > 1e-3 * scale and 0.3 < abs(phi) < np.pi - 0.3:
        alt = amp * abs(g) * np.sin(w * tt - phi)
        err_alt = np.max(np.abs(y[1:] - alt)) / scale
        n_discrim += 1
        if not err_alt > 100 * err:
            phase_discrim_ok = False

c.check("random stable G (240, incl. D!=0, repeated poles, RHP zeros): late output == A|G|sin(wt+argG)",
        worst_rel < 1e-6, f"worst relative error {worst_rel:.2e}, feedthrough cases {n_feed}")
c.check("zero-state: y(0)=0 for all random cases (no impulse / jump at t=0)",
        worst_y0 < 1e-9, f"max |y(0)| = {worst_y0:.2e}")
c.check("phase sign discriminates: sin(wt - argG) is much worse than sin(wt + argG)",
        phase_discrim_ok and n_discrim > 50, f"{n_discrim} discriminating cases")

# ---------------------------------------------------------------------------
# 2. Transient bound |r(t)| <= K (1+t)^(mu-1) e^(-sigma t) for a triple pole.
# ---------------------------------------------------------------------------
p = -0.7
den = np.real(np.poly([p, p, p, -2.0 + 1j, -2.0 - 1j]))
num = np.array([1.0, -0.5, 2.0, 0.3, 1.0, 0.7])   # proper, D = 1
w, amp = 1.3, 2.0
tg = np.linspace(0, 25, 1001)          # keep r(t) well above round-off (env(25) ~ 1.7e-5)
y = exact_response(num, den, w, amp, tg)
ys, _ = claimed(num, den, w, amp, tg)
r = y - ys
env = (1 + tg) ** 2 * np.exp(-0.7 * tg)
ratio = np.abs(r) / env
# independent Laurent expansion at the triple pole: f(s) = (s-p)^3 Y(s)
fnum = amp * w * num
fden = np.polymul(np.array([1.0, 4.0, 5.0]), np.array([1.0, 0.0, w ** 2]))


def f_der(k, x):
    """k-th derivative of fnum/fden at x by central finite differences on the exact rational."""
    h = 1e-3
    fx = lambda z: np.polyval(fnum, z) / np.polyval(fden, z)  # noqa: E731
    if k == 0:
        return fx(x)
    if k == 1:
        return (fx(x + h) - fx(x - h)) / (2 * h)
    return (fx(x + h) - 2 * fx(x) + fx(x - h)) / h ** 2


r3, r2, r1 = f_der(0, p), f_der(1, p), f_der(2, p) / 2
q = (r3 * tg ** 2 / 2 + r2 * tg + r1) * np.exp(p * tg)   # predicted dominant transient t^j e^{pt}
mask = tg >= 15
relq = np.max(np.abs(r[mask] - q[mask]) / np.abs(q[mask]).max())
c.check("triple pole at -0.7: transient r(t) = (r3 t^2/2 + r2 t + r1) e^{pt} + faster modes, i.e. t^j e^{p t} form",
        relq < 1e-4, f"relative mismatch on t in [15,25]: {relq:.2e}")
c.check("triple pole: |r|/((1+t)^2 e^{-0.7t}) bounded on [0,25] and near |r3|/2 at the end",
        ratio.max() < 10 * abs(r3) + 10 and abs(ratio[-1] - abs(r3 * 25 ** 2 / 2 + r2 * 25 + r1) / 26 ** 2) < 1e-3 * (abs(r3) + 1),
        f"sup ratio {ratio.max():.4g}, ratio(25) {ratio[-1]:.4g}, |r3|/2 = {abs(r3) / 2:.4g}")
# with power 1 instead of mu-1 = 2 the ratio must grow (bound is sharp in mu)
ratio_low = np.abs(r) / ((1 + tg) ** 1 * np.exp(-0.7 * tg))
c.check("power (mu-1)=2 is needed: with power 1 the ratio grows",
        ratio_low[tg >= 22].max() > 2 * ratio_low[(tg >= 5) & (tg <= 8)].max(),
        f"late {ratio_low[tg >= 22].max():.3g} vs mid {ratio_low[(tg >= 5) & (tg <= 8)].max():.3g}")

# ---------------------------------------------------------------------------
# 3. Exact symbolic check: inverse Laplace of Y(s) and subtract claimed steady state;
#    remainder must contain only the plant's modes (no sin/cos(wt) terms).
# ---------------------------------------------------------------------------
s, t = sp.symbols("s t")
tpos = sp.Symbol("t", positive=True)
Gs = (s - 3) * (s + sp.Rational(1, 2)) / ((s + 1) ** 2 * (s + 2))     # strictly proper, RHP zero
Gd = (2 * s ** 2 + s + 5) / ((s + 1) * (s ** 2 + 2 * s + 5))          # D = 2 != 0
for name, G, wv, Av in [("strictly proper, double pole", Gs, 2, sp.Rational(3, 2)),
                        ("biproper D=2", Gd, 3, 1)]:
    Y = Av * wv * G / (s ** 2 + wv ** 2)
    y_exact = sp.inverse_laplace_transform(sp.apart(Y, s), s, tpos)
    y_exact = sp.simplify(y_exact.subs(sp.Heaviside(tpos), 1))
    Giw = sp.nsimplify(G.subs(s, sp.I * wv))
    yss = sp.expand_complex(Av * sp.Abs(Giw) * sp.sin(wv * tpos + sp.arg(Giw)))
    yss = sp.expand(sp.expand_trig(yss))
    rem = sp.expand(sp.expand_trig(y_exact) - yss)
    rem_s = sp.simplify(rem)
    # remainder must be free of sin(w t), cos(w t) and tend to 0
    no_osc = not rem_s.has(sp.sin(wv * tpos)) and not rem_s.has(sp.cos(wv * tpos))
    lim = sp.limit(rem_s, tpos, sp.oo)
    c.check(f"sympy exact inverse Laplace ({name}): y - A|G|sin(wt+argG) has no sin/cos(wt) and -> 0",
            no_osc and lim == 0, f"remainder = {rem_s}")
    # exact residue at i w vs 1/(2i) * A G(iw)  (sympy series-based residue)
    res = sp.residue(Y, s, sp.I * wv)
    c.check(f"sympy residue at s=i*w ({name}) equals A G(iw)/(2i)",
            sp.simplify(res - Av * Giw / (2 * sp.I)) == 0, f"residue = {sp.nsimplify(res)}")
    R = sp.cancel(Y - res / (s - sp.I * wv) - sp.conjugate(res) / (s + sp.I * wv))
    denR = sp.denom(R)
    c.check(f"R(s) has no pole at +-iw and is strictly proper ({name})",
            sp.simplify(denR.subs(s, sp.I * wv)) != 0 and sp.degree(sp.numer(R), s) < sp.degree(denR, s),
            f"den R = {sp.factor(denR)}")

# ---------------------------------------------------------------------------
# 4. Limiting / special cases.
# ---------------------------------------------------------------------------
# 4a. G = D constant: y = D A sin(wt) exactly for all t (no transient).
tg2 = np.linspace(0, 10, 101)
Dc, wv, Av = -2.5, 1.7, 0.8
ystat = Dc * Av * np.sin(wv * tg2)
ycl, _ = claimed(np.array([Dc]), np.array([1.0]), wv, Av, tg2)
c.check("G = D (no poles): y = D A sin(wt) exactly for all t; formula handles D<0 via phase pi",
        np.max(np.abs(ycl - ystat)) < 1e-12, f"max diff {np.max(np.abs(ycl - ystat)):.1e}")

# 4b. zero at +-iw: output -> 0 (random cases).
worst_notch = 0.0
for k in range(40):
    wv = float(rng.uniform(0.3, 5.0))
    num, den, poles = random_stable_G(rng, zero_at=wv)
    sigma = min(-poles.real)
    tt = 45.0 / sigma + 10 + np.linspace(0, 2 * np.pi / wv, 7)
    y = exact_response(num, den, wv, 1.0, tt)
    worst_notch = max(worst_notch, np.max(np.abs(y)) / (np.max(np.abs(num)) + 1e-12))
c.check("G(iw)=0 (zero at +-iw): output tends to 0 (zero-amplitude interpretation)",
        worst_notch < 1e-7, f"max late |y| (normalised) {worst_notch:.2e}")

# 4c. w -> 0: amplitude -> |G(0)| A ; w -> inf, strictly proper: amplitude -> 0.
num, den = np.array([2.0, 3.0]), np.array([1.0, 3.0, 2.0])     # G(0)=1.5
wv = 0.01
tt = 40 + np.linspace(0, 2 * np.pi / wv, 400)
y = exact_response(num, den, wv, 1.0, tt)
c.check("low-frequency limit: late amplitude ~ |G(0)| = 1.5",
        abs(np.max(np.abs(y)) - 1.5) < 1e-2, f"amp {np.max(np.abs(y)):.5f}")
wv = 200.0
tt = 40 + np.linspace(0, 2 * np.pi / wv, 400)
y = exact_response(num, den, wv, 1.0, tt)
c.check("high-frequency limit (strictly proper): late amplitude ~ 2/w -> 0",
        abs(np.max(np.abs(y)) - 2.0 / wv) < 2e-4, f"amp {np.max(np.abs(y)):.6f} vs 2/w={2 / wv:.6f}")

# ---------------------------------------------------------------------------
# 5. Hypotheses matter: unstable / marginal G do not converge to the formula.
# ---------------------------------------------------------------------------
num, den = np.array([1.0]), np.array([1.0, -0.2])     # pole at +0.2
tt = np.array([30.0, 30.5, 31.0])
y = exact_response(num, den, 1.0, 1.0, tt)
ycl, _ = claimed(num, den, 1.0, 1.0, tt)
c.check("hypothesis check: unstable pole -> deviation from formula grows (simulator discriminates)",
        np.max(np.abs(y - ycl)) > 100, f"deviation {np.max(np.abs(y - ycl)):.3g}")

# ---------------------------------------------------------------------------
# 6. Units / scaling: linear in A; time-scaling G(s/a) at frequency a*w gives same amplitude/phase.
# ---------------------------------------------------------------------------
num, den = np.array([1.0, -1.0, 4.0]), np.array([1.0, 2.0, 3.0, 1.0])
tt = 60 + np.linspace(0, 5, 11)
y1 = exact_response(num, den, 0.9, 1.0, tt)
y3 = exact_response(num, den, 0.9, 3.0, tt)
c.check("linearity in A (units of y = units of G * units of u)",
        np.max(np.abs(y3 - 3 * y1)) < 1e-9, f"diff {np.max(np.abs(y3 - 3 * y1)):.1e}")
a = 4.0
# G(s/a) = num(s/a)/den(s/a)
num_a = np.array([num[i] / a ** (len(num) - 1 - i) for i in range(len(num))])
den_a = np.array([den[i] / a ** (len(den) - 1 - i) for i in range(len(den))])
ya = exact_response(num_a, den_a, 0.9 * a, 1.0, tt / a)
c.check("time-scaling: G(s/a) driven at a*w at time t/a gives the same output (frequency has units 1/time)",
        np.max(np.abs(ya - y1)) < 1e-8, f"diff {np.max(np.abs(ya - y1)):.1e}")

print(f"runtime {time.time() - T0:.1f}s")
c.finish()
