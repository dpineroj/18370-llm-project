"""Verify 1.5.easy: Bode asymptotes of G(s)=(s+a)/a are within ~3.01 dB (magnitude) and ~5.71 deg (phase)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import signal
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.5.easy")

# ---------- exact symbolic form ----------
s, w, a = sp.symbols("s omega a", positive=True)
G = (sp.I * w + a) / a
re, im = sp.re(sp.expand(G)), sp.im(sp.expand(G))
c.check("Re G(iw) = 1 exactly (sympy)", sp.simplify(re - 1) == 0, f"Re={re}")
c.check("Im G(iw) = w/a exactly (sympy)", sp.simplify(im - w / a) == 0, f"Im={im}")
mag2 = sp.simplify(sp.Abs(G) ** 2)
c.check("|G|^2 = 1 + (w/a)^2 (sympy)", sp.simplify(mag2 - (1 + (w / a) ** 2)) == 0, f"|G|^2={mag2}")

# ---------- numerical frequency response via scipy (independent of formula) ----------
grid = np.logspace(-6, 6, 200001)  # x = w/a
for aval in (0.37, 1.0, 52.0):
    num, den = [1.0 / aval, 1.0], [1.0]  # (s + a)/a = s/a + 1
    wgrid = grid * aval
    _, H = signal.freqs(num, den, worN=wgrid)
    logmag = np.log10(np.abs(H))
    ph = np.degrees(np.angle(H))
    claimed_logmag = 0.5 * np.log10(1 + grid**2)
    claimed_ph = np.degrees(np.arctan(grid))
    c.check(f"a={aval}: log|G| = 0.5 log(1+x^2) (scipy freqs)",
            np.max(np.abs(logmag - claimed_logmag)) < 1e-10,
            f"maxdiff={np.max(np.abs(logmag - claimed_logmag)):.2e}")
    c.check(f"a={aval}: angle G = arctan x in (0,90) (scipy freqs)",
            np.max(np.abs(ph - claimed_ph)) < 1e-8 and ph.min() > 0 and ph.max() < 90,
            f"maxdiff={np.max(np.abs(ph - claimed_ph)):.2e}, range=({ph.min():.3g},{ph.max():.6g})")

# Use a = 1 sample for the remaining dense-grid checks (results are a-invariant in x)
aval = 3.3
wgrid = grid * aval
_, H = signal.freqs([1 / aval, 1.0], [1.0], worN=wgrid)
L = np.log10(np.abs(H))
P = np.degrees(np.angle(H))
logw_a = np.log10(wgrid) - np.log10(aval)

# ---------- magnitude asymptote errors ----------
low = wgrid < aval
high = wgrid > aval
err_low = L[low] - 0.0
err_high = L[high] - logw_a[high]
c.check("low asymptote error >= 0 and max approaches log10(sqrt2)",
        err_low.min() >= -1e-15 and abs(err_low.max() - np.log10(np.sqrt(2))) < 1e-4,
        f"max={err_low.max():.6f}, log sqrt2={np.log10(np.sqrt(2)):.6f}")
c.check("high asymptote error >= 0 and max approaches log10(sqrt2)",
        err_high.min() >= -1e-15 and abs(err_high.max() - np.log10(np.sqrt(2))) < 1e-4,
        f"max={err_high.max():.6f}")
# error formula 0.5 log(1+min(x,1/x)^2)
errpiece = np.where(low, L, L - logw_a)
errformula = 0.5 * np.log10(1 + np.minimum(grid, 1 / grid) ** 2)
c.check("asymptote error = 0.5 log(1+min(x,1/x)^2) on whole grid",
        np.max(np.abs(errpiece - errformula)) < 1e-10, f"maxdiff={np.max(np.abs(errpiece-errformula)):.2e}")
# exact error at w=a in dB
dB_at_a = 20 * np.log10(abs(complex(1, 1)))
c.check("error at w=a is 3.01 dB (0.1505 decades)", abs(dB_at_a - 3.0103) < 1e-3 and
        abs(np.log10(abs(complex(1, 1))) - 0.1505) < 1e-4, f"{dB_at_a:.4f} dB")
e10 = np.log10(abs(complex(1, 0.1)))
e10b = np.log10(abs(complex(1, 10))) - 1.0
c.check("error at a/10 and 10a is 0.00216", abs(e10 - 0.00216) < 5e-6 and abs(e10b - 0.00216) < 5e-6,
        f"{e10:.6f}, {e10b:.6f}")
# limiting cases
c.check("limit x->0: log|G| -> 0",
        abs(L[0]) < 1e-11, f"x={grid[0]:.0e}, log|G|={L[0]:.2e}")
c.check("limit x->inf: log|G| - (log w - log a) -> 0",
        abs(L[-1] - logw_a[-1]) < 1e-11, f"x={grid[-1]:.0e}, diff={L[-1]-logw_a[-1]:.2e}")
xs = sp.symbols("x", positive=True)
lim_hi = sp.limit(sp.log(sp.sqrt(1 + xs**2), 10) - sp.log(xs, 10), xs, sp.oo)
lim_lo = sp.limit(sp.log(sp.sqrt(1 + xs**2), 10), xs, 0)
c.check("sympy limits of magnitude asymptote errors are 0", lim_hi == 0 and lim_lo == 0, f"{lim_hi}, {lim_lo}")

# ---------- phase ----------
b1 = wgrid < aval / 10
b3 = wgrid > 10 * aval
b2 = ~b1 & ~b3
mid_line = 45 + 45 * logw_a
e1 = np.abs(P[b1] - 0)
e3 = np.abs(P[b3] - 90)
e2 = P[b2] - mid_line[b2]
bound = np.degrees(np.arctan(0.1))
c.check("arctan(0.1) = 5.71 deg", abs(bound - 5.71) < 0.005, f"{bound:.5f}")
c.check("phase error on w<a/10 <= 5.71 deg, sup -> 5.71",
        e1.max() <= bound + 1e-9 and e1.max() > bound - 1e-3, f"max={e1.max():.5f}")
c.check("phase error on w>10a <= 5.71 deg, sup -> 5.71",
        e3.max() <= bound + 1e-9 and e3.max() > bound - 1e-3, f"max={e3.max():.5f}")
c.check("middle line max |error| <= 5.71 deg on dense grid",
        np.max(np.abs(e2)) <= bound + 1e-6, f"max={np.max(np.abs(e2)):.5f}")
# exact band-edge errors of the middle line (independent grid with exact endpoints)
xm = np.logspace(-1, 1, 400001)
xm[0], xm[-1] = 0.1, 10.0
em = np.degrees(np.arctan(xm)) - (45 + 45 * np.log10(xm))
c.check("middle line |error| max is attained at the band edges = 5.71 deg",
        abs(abs(em[0]) - bound) < 1e-9 and abs(abs(em[-1]) - bound) < 1e-9
        and np.argmax(np.abs(em)) in (0, len(xm) - 1),
        f"edges={em[0]:.5f},{em[-1]:.5f}; argmax idx={np.argmax(np.abs(em))}")
middle_at_one = 45 + 45 * np.log10(1.0)
middle_at_low_edge = 45 + 45 * np.log10(0.1)
middle_at_high_edge = 45 + 45 * np.log10(10)
c.check("middle line exact at w=a, 0 at a/10, 90 at 10a",
        abs(middle_at_one - np.degrees(np.arctan(1))) < 1e-12
        and abs(middle_at_low_edge) < 1e-12 and abs(middle_at_high_edge - 90) < 1e-12, "")
# Compare adjacent samples of the actual piecewise approximation at both joins.
phase_approx = np.where(b1, 0.0, np.where(b3, 90.0, mid_line))
join_indices = np.flatnonzero(np.diff(b1) | np.diff(b3))
max_step = 45 * np.max(np.diff(np.log10(grid)))
c.check("no jump at either phase approximation join",
        len(join_indices) == 2 and np.all(np.abs(np.diff(phase_approx)[join_indices]) <= max_step + 1e-12))

# interior extrema: independent optimizer (scalar bounded) + sympy stationary points
def err_mid(lx):
    return np.degrees(np.arctan(10**lx)) - (45 + 45 * lx)

rmin = minimize_scalar(err_mid, bounds=(-1, 0), method="bounded", options={"xatol": 1e-12})
rmax = minimize_scalar(lambda t: -err_mid(t), bounds=(0, 1), method="bounded", options={"xatol": 1e-12})
xmin, xmax = 10**rmin.x, 10**rmax.x
c.check("interior minimum ~ -5.29 deg near x=0.394",
        abs(rmin.fun + 5.29) < 0.01 and abs(xmin - 0.394) < 0.002, f"err={rmin.fun:.4f} at x={xmin:.4f}")
c.check("interior maximum ~ +5.29 deg near x=2.54",
        abs(-rmax.fun - 5.29) < 0.01 and abs(xmax - 2.54) < 0.005, f"err={-rmax.fun:.4f} at x={xmax:.4f}")
fsym = 180 / sp.pi * sp.atan(xs) - (45 + 45 * sp.log(xs, 10))
crit = sp.solve(sp.diff(fsym, xs), xs)
critv = sorted(float(r) for r in crit)
c.check("sympy stationary points x = 0.394, 2.54 (reciprocal pair)",
        len(critv) == 2 and abs(critv[0] - 0.394) < 0.001 and abs(critv[1] - 2.54) < 0.005
        and abs(critv[0] * critv[1] - 1) < 1e-12, f"{critv}")
# dense-grid interior extrema agree
inner = (xm > 0.15) & (xm < 1 / 0.15)  # away from band edges
c.check("dense grid interior extrema ~ +-5.29 deg (< edge error)",
        abs(em[inner].min() + 5.29) < 0.01 and abs(em[inner].max() - 5.29) < 0.01
        and abs(em[inner].min()) < bound,
        f"min={em[inner].min():.4f} at x={xm[inner][np.argmin(em[inner])]:.4f}, "
        f"max={em[inner].max():.4f} at x={xm[inner][np.argmax(em[inner])]:.4f}")
# phase limits
c.check("limit x->0 phase -> 0, x->inf phase -> 90",
        P[0] < 1e-4 and 90 - P[-1] < 1e-4, f"{P[0]:.2e}, {P[-1]:.6f}")

# ---------- overall claim ----------
mag_err_dB_all = 20 * np.max(np.abs(errpiece))
c.check("overall magnitude approx within ~3.01 dB",
        mag_err_dB_all <= 3.0103 + 1e-6, f"{mag_err_dB_all:.5f} dB")
c.check("overall phase approx within ~5.71 deg",
        np.max(np.abs(P - phase_approx)) <= bound + 1e-6, f"{np.max(np.abs(P - phase_approx)):.5f}")

# random spot checks across a values (seeded)
rng = np.random.default_rng(0)
ok = True
worst = 0.0
for _ in range(2000):
    av = 10 ** rng.uniform(-3, 3)
    wv = av * 10 ** rng.uniform(-4, 4)
    g = (1j * wv + av) / av
    lm = np.log10(abs(g))
    approx = 0.0 if wv < av else np.log10(wv) - np.log10(av)
    worst = max(worst, abs(lm - approx))
    ph = np.degrees(np.angle(g))
    x = wv / av
    pa = 0.0 if x < 0.1 else (90.0 if x > 10 else 45 + 45 * np.log10(x))
    ok &= abs(ph - pa) <= bound + 1e-9
c.check("random (a,w) spot checks: mag err <= log sqrt2, phase err <= 5.71",
        ok and worst <= np.log10(np.sqrt(2)) + 1e-12, f"worst mag={worst:.5f}")

c.finish()
