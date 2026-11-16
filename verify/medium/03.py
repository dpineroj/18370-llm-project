"""Verify 1.3.medium: both the 2-norm and the inf-norm over all of R are time-delay invariant."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import integrate, optimize

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.3.medium")
rng = np.random.default_rng(20261116)

# ---------------------------------------------------------------------------
# 1. Exact symbolic 2-norm with a symbolic delay tau (sympy integrates over R).
# ---------------------------------------------------------------------------
# Exact sympy integrals for rational signals at concrete rational delays (symbolic-tau
# integration of Gaussian/trig signals can take unbounded time in sympy).
t = sp.symbols("t", real=True)
sym_signals = {
    "lorentzian": 1 / (1 + t**2),
    "t/(1+t^2)": t / (1 + t**2),
    "(1-t)/(4+t^2)": (1 - t) / (4 + t**2),
}
for name, u in sym_signals.items():
    n0 = sp.integrate(u**2, (t, -sp.oo, sp.oo))
    diffs = [sp.simplify(sp.integrate(u.subs(t, t - tv) ** 2, (t, -sp.oo, sp.oo)) - n0)
             for tv in (sp.Rational(-22, 3), sp.Rational(5, 2))]
    c.check(f"sympy exact ||u_tau||_2^2 == ||u||_2^2 at tau = -22/3, 5/2 ({name})",
            all(d == 0 for d in diffs), f"||u||^2={n0}, diffs={diffs}")

# ---------------------------------------------------------------------------
# 2. Random smooth L2 signals, adaptive quadrature over R, random delays.
# ---------------------------------------------------------------------------
def make_signal(rng):
    k = rng.integers(2, 6)
    amp = rng.normal(size=k)
    cen = rng.uniform(-5, 5, size=k)
    wid = rng.uniform(0.3, 2.0, size=k)
    freq = rng.uniform(0, 4, size=k)
    ph = rng.uniform(0, 2 * np.pi, size=k)
    tail = rng.normal()  # slowly decaying (non-Gaussian) tail term

    def u(x):
        x = np.asarray(x, dtype=float)
        s = np.zeros_like(x)
        for A, C, W, F, P in zip(amp, cen, wid, freq, ph):
            s = s + A * np.exp(-((x - C) / W) ** 2) * np.cos(F * x + P)
        return s + tail / (1 + (x - 1.0) ** 2)

    return u, cen


def l2sq(f, centers):
    pts = sorted(set(np.round(np.concatenate([centers, [1.0]]), 6)))
    total = 0.0
    edges = [-np.inf] + list(pts) + [np.inf]
    for lo, hi in zip(edges[:-1], edges[1:]):
        val, _ = integrate.quad(lambda x: f(x) ** 2, lo, hi, limit=400, epsabs=1e-13, epsrel=1e-12)
        total += val
    return total


worst2 = 0.0
for trial in range(12):
    u, cen = make_signal(rng)
    n0 = l2sq(u, cen)
    for tv in rng.uniform(-50, 50, size=4):
        ut = lambda x, tv=tv, u=u: u(x - tv)  # noqa: E731
        n1 = l2sq(ut, cen + tv)
        worst2 = max(worst2, abs(n1 - n0) / n0)
c.check("quadrature: ||u_tau||_2 == ||u||_2 (12 random signals x 4 random delays)", worst2 < 1e-7,
        f"max rel err in squared norm = {worst2:.2e}")

# ---------------------------------------------------------------------------
# 3. Discrete-grid exact check: integer-sample shift on a zero-padded grid.
#    Sum of squares and max|.| must be bit-identical (permutation of samples).
# ---------------------------------------------------------------------------
N = 200001
dt = 1e-3
grid = (np.arange(N) - N // 2) * dt
pad = 60000
ok_disc = True
detail_disc = []
for trial in range(5):
    u, _ = make_signal(rng)
    vals = u(grid)
    vals[:pad] = 0.0
    vals[-pad:] = 0.0  # compact support so the shift is a pure permutation
    for k in rng.integers(-pad + 1, pad, size=3):
        sh = np.roll(vals, int(k))
        e2 = abs(np.sum(sh**2) - np.sum(vals**2))
        einf = abs(np.max(np.abs(sh)) - np.max(np.abs(vals)))
        ok_disc &= (e2 <= 1e-9 * np.sum(vals**2)) and (einf == 0.0)
        detail_disc.append((e2, einf))
c.check("sampled compact-support signal: shifted 2-norm and inf-norm equal unshifted",
        ok_disc, f"max |d||.||_2^2|={max(d[0] for d in detail_disc):.2e}, max |d||.||_inf|={max(d[1] for d in detail_disc):.2e}")

# ---------------------------------------------------------------------------
# 4. Inf-norm via dense sampling + local optimization, non-integer random delays.
# ---------------------------------------------------------------------------
def supnorm(f, lo, hi):
    xs = np.linspace(lo, hi, 400001)
    v = np.abs(f(xs))
    i = int(np.argmax(v))
    res = optimize.minimize_scalar(lambda x: -abs(float(f(np.array([x]))[0])),
                                   bounds=(xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]), method="bounded",
                                   options={"xatol": 1e-12})
    return max(v[i], -res.fun)


worstinf = 0.0
for trial in range(12):
    u, _ = make_signal(rng)
    s0 = supnorm(u, -40, 40)
    for tv in rng.uniform(-30, 30, size=4):
        s1 = supnorm(lambda x, tv=tv, u=u: u(x - tv), -40 + tv, 40 + tv)
        worstinf = max(worstinf, abs(s1 - s0) / s0)
c.check("dense sampling + optimizer: ||u_tau||_inf == ||u||_inf (12 signals x 4 delays)", worstinf < 1e-9,
        f"max rel err = {worstinf:.2e}")

# Inf-norm for a signal whose sup is NOT attained (approached as t -> +inf): u = tanh(t)
f_tanh = np.tanh
for tv in (-1e3, 3.7, 1e3):
    xs = np.linspace(-1e4, 1e4, 2_000_001)
    s0 = np.max(np.abs(f_tanh(xs)))
    s1 = np.max(np.abs(f_tanh(xs - tv)))
    c.check(f"non-attained sup (tanh), tau={tv}: both sups -> 1", abs(s0 - 1) < 1e-12 and abs(s1 - 1) < 1e-12,
            f"sup|u|={s0!r}, sup|u_tau|={s1!r}")

# Non-L2 signal sin(t): ||.||_2 = inf for both u and u_tau (truncated norms grow without bound alike)
Ts = [10.0, 100.0, 1000.0]
tvs = 2.3
g0 = [integrate.quad(lambda x: np.sin(x) ** 2, -T, T, limit=2000)[0] for T in Ts]
g1 = [integrate.quad(lambda x: np.sin(x - tvs) ** 2, -T, T, limit=2000)[0] for T in Ts]
c.check("non-L2 sin(t): truncated 2-norms of u and u_tau both diverge (~T)",
        all(abs(a_ / T - 1) < 0.1 and abs(b_ / T - 1) < 0.1 for a_, b_, T in zip(g0, g1, Ts)),
        f"u: {np.round(g0, 2)}, u_tau: {np.round(g1, 2)}")

# ---------------------------------------------------------------------------
# 5. Contrast cases: same machinery MUST detect non-invariance for quantities that are not delay-invariant.
# ---------------------------------------------------------------------------
u, cen = make_signal(np.random.default_rng(7))
tv = 6.0
# (a) half-line norm on [0, inf) changes under delay
h0 = integrate.quad(lambda x: u(x) ** 2, 0, np.inf, limit=400)[0]
h1 = integrate.quad(lambda x: u(x - tv) ** 2, 0, np.inf, limit=400)[0]
c.check("contrast: norm over [0,inf) (not R) changes under delay", abs(h1 - h0) / h0 > 1e-3,
        f"{h0:.6f} vs {h1:.6f}")
# (b) time-weighted 2-norm int t^2 u^2 changes under delay
w0 = integrate.quad(lambda x: x**2 * np.exp(-x**2), -np.inf, np.inf)[0]
w1 = integrate.quad(lambda x: x**2 * np.exp(-(x - tv) ** 2), -np.inf, np.inf)[0]
c.check("contrast: time-weighted norm int t^2 u^2 dt changes under delay", abs(w1 - w0) / w0 > 1e-3,
        f"{w0:.6f} vs {w1:.6f}")
# (c) time scaling u(2t) changes the 2-norm (by 1/sqrt 2) even though it leaves inf-norm unchanged
g = lambda x: np.exp(-x**2)  # noqa: E731
s0 = l2sq(g, np.array([0.0]))
s2 = l2sq(lambda x: g(2 * x), np.array([0.0]))
c.check("contrast: time scaling u(2t) changes ||.||_2^2 by factor 1/2 (quadrature is sensitive)",
        abs(s2 / s0 - 0.5) < 1e-9, f"ratio = {s2 / s0:.12f}")
# (d) sup over a finite window [-5,5] changes under delay
x5 = np.linspace(-5, 5, 200001)
m0 = np.max(np.abs(np.exp(-x5**2)))
m1 = np.max(np.abs(np.exp(-(x5 - tv) ** 2)))
c.check("contrast: sup over finite window [-5,5] changes under delay", abs(m1 - m0) > 0.1, f"{m0:.4f} vs {m1:.4f}")
# (e) symbolic: half-line 2-norm of a Gaussian depends on tau
tau = sp.symbols("tau", real=True)
hl = sp.simplify(sp.integrate(sp.exp(-2 * (t - tau) ** 2), (t, 0, sp.oo)))
c.check("contrast (sympy): half-line 2-norm^2 of shifted Gaussian depends on tau", tau in hl.free_symbols,
        f"int_0^inf = {hl}")

c.finish()
