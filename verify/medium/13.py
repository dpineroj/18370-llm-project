"""Verify 1.13.medium: |W1(sigma+jw)| for W1=1/(s^3+2s^2+2s+1), sigma=0.1,1,10 is strictly decreasing in w, strictly nested in sigma, -60 dB/dec, with the tabulated values and -3 dB frequencies."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.optimize import brentq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.13.medium")

DEN = np.array([1.0, 2.0, 2.0, 1.0])


def mag(sig, w):
    """|W1(sig + j w)| by direct complex evaluation of the denominator polynomial."""
    s = np.asarray(sig) + 1j * np.asarray(w)
    return 1.0 / np.abs(np.polyval(DEN, s))


def tol_of(txt):
    """Half a unit in the last displayed digit of a decimal or 'm e k' string."""
    if "e" in txt:
        m, e = txt.split("e")
        dec = len(m.split(".")[1]) if "." in m else 0
        return 0.5 * 10.0 ** (-dec) * 10.0 ** int(e)
    dec = len(txt.split(".")[1]) if "." in txt else 0
    return 0.5 * 10.0 ** (-dec)


# ---------------- exact symbolic: |W1|^2 rational function ----------------
sg, om, x = sp.symbols("sigma omega x", real=True)
s_expr = sg + sp.I * om
den_c = sp.expand(s_expr**3 + 2 * s_expr**2 + 2 * s_expr + 1)
re_d, im_d = sp.re(den_c), sp.im(den_c)
f_direct = sp.expand(re_d**2 + im_d**2)  # |den|^2 as poly in sigma, omega
f_x = sp.expand(f_direct.subs(om, sp.sqrt(x)))
claim_f = x**3 + (3 * sg**2 + 4 * sg) * x**2 + (3 * sg**4 + 8 * sg**3 + 8 * sg**2 + 2 * sg) * x + (sg**3 + 2 * sg**2 + 2 * sg + 1) ** 2
c.check("general f_sigma(x) coefficients match direct |den(sigma+jw)|^2 expansion (exact)",
        sp.simplify(f_x - claim_f) == 0, f"difference = {sp.simplify(f_x - claim_f)}")
claim_factored = ((sg + 1) ** 2 + om**2) * ((om**2 + sg**2 + sg + 1) ** 2 - 3 * om**2)
c.check("factored headline formula equals |den|^2 (exact)",
        sp.expand(claim_factored - f_direct) == 0, "")
c.check("sigma=0 gives f_0 = 1 + x^3 (Butterworth)",
        sp.expand(f_x.subs(sg, 0) - (1 + x**3)) == 0, str(sp.expand(f_x.subs(sg, 0))))

table_f = {
    sp.Rational(1, 10): x**3 + sp.Rational(43, 100) * x**2 + sp.Rational(2883, 10000) * x + sp.Rational(1490841, 1000000),
    sp.Integer(1): x**3 + 7 * x**2 + 21 * x + 36,
    sp.Integer(10): x**3 + 340 * x**2 + 38820 * x + 1490841,
}
for sv, fv in table_f.items():
    diff = sp.expand(f_x.subs(sg, sv) - fv)
    c.check(f"tabulated f_sigma for sigma={sv} exact", diff == 0, f"diff={diff}")

# ---------------- exact values ----------------
W = lambda s: 1 / (s**3 + 2 * s**2 + 2 * s + 1)  # noqa: E731
c.check("W1(0.1) = 1000/1221 exactly", sp.nsimplify(W(sp.Rational(1, 10))) == sp.Rational(1000, 1221), str(W(sp.Rational(1, 10))))
c.check("W1(1) = 1/6 exactly", W(sp.Integer(1)) == sp.Rational(1, 6), str(W(sp.Integer(1))))
c.check("W1(10) = 1/1221 exactly", W(sp.Integer(10)) == sp.Rational(1, 1221), str(W(sp.Integer(10))))
v13 = sp.Abs(sp.expand(W(1 + 3 * sp.I)))
c.check("|W1(1+3j)| = 1/39 exactly", sp.simplify(v13 - sp.Rational(1, 39)) == 0, str(sp.simplify(v13)))
# limiting/special: unity DC gain, Butterworth -3 dB at w=1
c.check("unity DC gain W1(0)=1 and |W1(j1)|=1/sqrt2 (cutoff 1 rad/s)",
        W(sp.Integer(0)) == 1 and sp.simplify(sp.Abs(W(sp.I)) - 1 / sp.sqrt(2)) == 0, "")

# ---------------- monotonicity in omega (exact + dense numeric) ----------------
# f_sigma(x) strictly increasing on x>=0 iff ... check coefficient positivity exactly for sigma in table and symbolically for sigma>0
coeffs = sp.Poly(f_x, x).all_coeffs()
pos_sym = all(sp.Poly(sp.expand(cf), sg).all_coeffs() and all(co >= 0 for co in sp.Poly(sp.expand(cf), sg).all_coeffs()) for cf in coeffs)
c.check("all x-coefficients of f_sigma are polynomials in sigma with nonnegative coeffs (=> positive for sigma>0)",
        pos_sym, f"{[sp.factor(cf) for cf in coeffs]}")
# derivative df/dx > 0 on x>0 for sigma values: count real roots of f'(x) in (0,inf) exactly
for sv in [sp.Rational(1, 10), sp.Integer(1), sp.Integer(10)]:
    dfx = sp.Poly(sp.diff(f_x.subs(sg, sv), x), x)
    nroots = len([r for r in sp.real_roots(dfx) if r > 0])
    c.check(f"sigma={sv}: f'(x) has no positive real root and f'(0)>=0 (exact)",
            nroots == 0 and dfx.eval(0) >= 0, f"positive roots={nroots}, f'(0)={dfx.eval(0)}")

w = np.concatenate([np.linspace(0, 20, 100001), np.logspace(np.log10(20), 4, 50000)[1:]])
curves = {sv: mag(sv, w) for sv in [0.0, 0.1, 1.0, 10.0]}
for sv in [0.1, 1.0, 10.0]:
    d = np.diff(curves[sv])
    c.check(f"sigma={sv}: |W1| strictly decreasing on dense grid ({w.size} pts, 0..1e4)",
            np.all(d < 0), f"max diff = {d.max():.3e}")
    c.check(f"sigma={sv}: max over grid attained at w=0 and equals W1(sigma)",
            np.argmax(curves[sv]) == 0 and abs(curves[sv][0] - 1 / ((sv + 1) * (sv**2 + sv + 1))) < 1e-14,
            f"max={curves[sv].max():.6g}")

# ---------------- ordering of curves ----------------
c.check("dense grid: |W(10+jw)| < |W(1+jw)| < |W(0.1+jw)| < |W(jw)| everywhere",
        np.all(curves[10.0] < curves[1.0]) and np.all(curves[1.0] < curves[0.1]) and np.all(curves[0.1] < curves[0.0]), "")
# exact: f_{s2}(x) - f_{s1}(x) has positive coefficients in x for each adjacent pair
ok_pairs = []
for s1, s2 in [(0, sp.Rational(1, 10)), (sp.Rational(1, 10), 1), (1, 10)]:
    dpoly = sp.Poly(sp.expand(f_x.subs(sg, s2) - f_x.subs(sg, s1)), x)
    ok_pairs.append(all(co >= 0 for co in dpoly.all_coeffs()) and dpoly.eval(0) > 0)
c.check("exact: f_{sigma2}-f_{sigma1} has nonneg coeffs and positive constant for each adjacent pair", all(ok_pairs), str(ok_pairs))
# strictly decreasing in sigma on sigma > -1/2: 2D grid
SG = np.linspace(-0.49, 20, 600)[:, None]
WW = np.linspace(0, 50, 2000)[None, :]
M = mag(SG, WW)
c.check("2D grid sigma in (-0.49,20], w in [0,50]: |W1| strictly decreasing in sigma",
        np.all(np.diff(M, axis=0) < 0), f"max dM = {np.diff(M, axis=0).max():.3e}")
# some line with -1/2<sigma<0 does have a peak (claim says one 'could' appear)
mp = mag(-0.4, np.linspace(0, 3, 30001))
c.check("special case sigma=-0.4: a resonance peak exists (max > value at w=0)", mp.max() > mp[0] * (1 + 1e-6),
        f"peak={mp.max():.4f} vs W(-0.4)={mp[0]:.4f}")
# no peak for any sigma >= 0 on grid
SG2 = np.linspace(0, 20, 201)[:, None]
WW2 = np.linspace(0, 100, 20001)[None, :]
M2 = mag(SG2, WW2)
c.check("no resonance peak for any sigma in [0,20] (grid)", np.all(np.diff(M2, axis=1) < 0), "")

# ---------------- asymptotes ----------------
for sv in [0.1, 1.0, 10.0]:
    r = mag(sv, np.array([1e4, 1e6])) * np.array([1e4, 1e6]) ** 3
    slope = (np.log10(mag(sv, 1.1e5)) - np.log10(mag(sv, 1e5))) / np.log10(1.1)
    c.check(f"sigma={sv}: w^3|W1| -> 1 and slope -> -3 (=-60 dB/dec)",
            abs(r[1] - 1) < 1e-4 and abs(slope + 3) < 1e-3, f"w^3|W|={r}, slope={slope:.5f}")
big = 1e3
c.check("large sigma: W1(sigma) ~ sigma^-3", abs(W(big) * big**3 - 1) < 3e-3, f"{W(big) * big**3:.5f}")
c.check("sigma=10 curve ~1000x below sigma=0 at w=0 (ratio in [500,2000])", 500 < 1 / curves[10.0][0] < 2000, f"{1 / curves[10.0][0]:.1f}")

# ---------------- tabulated values ----------------
table = {
    0.0: ["0.8190", "0.7892", "0.5582", "0.11662", "7.930e-3", "9.978e-4", "1.249e-4", "1.000e-6"],
    1.0: ["0.16667", "0.15485", "0.12403", "0.05812", "6.974e-3", "9.658e-4", "1.239e-4", "9.997e-7"],
    10.0: ["8.190e-4", "8.163e-4", "8.085e-4", "7.781e-4", "6.098e-4", "3.199e-4", "8.593e-5", "9.832e-7"],
}
sig_of = {0.0: 0.1, 1.0: 1.0, 10.0: 10.0}
dbs = {
    0.1: [-1.73, -2.06, -5.06, -18.66, -42.01, -60.02, -78.07, -120.00],
    1.0: [-15.56, -16.20, -18.13, -24.71, -43.13, -60.30, -78.14, -120.00],
    10.0: [-61.73, -61.76, -61.85, -62.18, -64.30, -69.90, -81.32, -120.15],
}
ref0 = ["1", "0.9923", "0.7071", "0.12403", "8.000e-3", "1.000e-3", "1.25e-4", "1e-6"]
wt = np.array([0, 0.5, 1, 2, 5, 10, 20, 100])
bad = []
for key, vals in table.items():
    sv = sig_of[key]
    true = mag(sv, wt)
    for i, txt in enumerate(vals):
        if abs(true[i] - float(txt)) > tol_of(txt) * 1.001:
            bad.append(f"sigma={sv},w={wt[i]}: claimed {txt}, true {true[i]:.6g}")
        tdb = 20 * np.log10(true[i])
        if abs(tdb - dbs[sv][i]) > 0.005 + 1e-9:
            bad.append(f"sigma={sv},w={wt[i]}: claimed {dbs[sv][i]} dB, true {tdb:.4f}")
true0 = mag(0.0, wt)
for i, txt in enumerate(ref0):
    tol = 0 if txt in ("1", "1e-6") else tol_of(txt) * 1.001
    if abs(true0[i] - float(txt)) > max(tol, 1e-9 * float(txt)):
        bad.append(f"sigma=0,w={wt[i]}: claimed {txt}, true {true0[i]:.6g}")
c.check("all 32 tabulated magnitudes and 24 dB values match direct evaluation to displayed precision",
        len(bad) == 0, "; ".join(bad) if bad else "all ok")

# ---------------- -3 dB frequencies ----------------
claims3 = {0.0: "1", 0.1: "0.971", 1.0: "1.084", 10.0: "5.47"}
for sv, txt in claims3.items():
    g = lambda ww, sv=sv: mag(sv, ww) - mag(sv, 0.0) / np.sqrt(2)  # noqa: E731
    root = brentq(g, 1e-3, 100, xtol=1e-14)
    tol = 1e-9 if txt == "1" else tol_of(txt) * 1.001
    c.check(f"sigma={sv}: -3 dB frequency = {txt}", abs(root - float(txt)) <= tol, f"true {root:.6f}")
# exact for sigma=1: f_1(x) = 72
r1 = [r for r in sp.real_roots(sp.Poly(table_f[sp.Integer(1)] - 72, x)) if r > 0]
c.check("sigma=1 -3 dB exact: unique positive root of f_1(x)=72, sqrt -> 1.084",
        len(r1) == 1 and abs(float(sp.sqrt(r1[0])) - 1.084) < 5e-4, f"{[float(sp.sqrt(r)) for r in r1]}")

# ---------------- qualitative claims ----------------
mask = w >= 5
dd = np.abs(20 * np.log10(curves[0.1][mask] / curves[0.0][mask]))
c.check("sigma=0.1 within 0.1 dB of Butterworth for w>=5", dd.max() < 0.1, f"max dev {dd.max():.4f} dB")
lowdiff = 20 * np.log10(curves[0.1][0] / curves[0.0][0])
c.check("sigma=0.1 about 1.7 dB below Butterworth at w=0", abs(lowdiff + 1.73) < 0.01, f"{lowdiff:.4f} dB")
drop5 = 20 * np.log10(mag(10.0, 5.0) / mag(10.0, 0.0))
c.check("sigma=10 'flat to w~5': drop at w=5 less than 3 dB", -3 < drop5 < 0, f"{drop5:.3f} dB")

# ---------------- max modulus on half-planes ----------------
rng = np.random.default_rng(13)
okmm = []
for s0 in [0.0, 0.1, 1.0, 10.0]:
    re = s0 + np.concatenate([rng.exponential(1.0, 100000), rng.uniform(0, 1e-6, 20000), rng.uniform(0, 100, 20000)])
    im = np.concatenate([rng.normal(0, 3, 100000), rng.normal(0, 0.01, 20000), rng.uniform(-100, 100, 20000)])
    m = mag(re, im)
    okmm.append(m.max() <= mag(s0, 0.0) * (1 + 1e-12))
c.check("max-modulus: |W1(s)| <= W1(sigma0) on random samples of Re s >= sigma0 (sigma0=0,0.1,1,10)", all(okmm), str(okmm))
c.check("||W1||_inf = 1 on the imaginary axis grid", abs(curves[0.0].max() - 1) < 1e-15 and curves[0.0].max() <= 1, f"{curves[0.0].max()}")

c.finish()
