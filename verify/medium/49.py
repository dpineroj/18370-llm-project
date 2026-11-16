"""Verify 1.49.medium: Gyr = a/(s+a+1), Gyd = 1/((s-1)(s+a+1)); loop NOT internally stable (hidden pole at s=1)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.49.medium")
s, t = sp.symbols("s t")
a = sp.symbols("a", positive=True)

P = 1 / (s**2 - 1)
C = a * (s - 1)

# --- Independent derivation: solve the loop equations as a linear system (not via the 1/(1+PC) formulas) ---
Y, U, R, D = sp.symbols("Y U R D")
sol = sp.solve([sp.Eq(U, C * (R - Y)), sp.Eq(Y, P * (U + D))], [Y, U], dict=True)[0]
Gyr = sp.cancel(sp.diff(sol[Y], R))
Gyd = sp.cancel(sp.diff(sol[Y], D))
Gur = sp.cancel(sp.diff(sol[U], R))
Gud = sp.cancel(sp.diff(sol[U], D))

claim_yr = a / (s + a + 1)
claim_yd = 1 / ((s - 1) * (s + a + 1))
claim_ur = a * (s - 1) * (s + 1) / (s + a + 1)
claim_ud = -a / (s + a + 1)

c.check("Gyr from loop equations equals a/(s+a+1)", sp.simplify(Gyr - claim_yr) == 0, f"derived {Gyr}")
c.check("Gyd from loop equations equals 1/((s-1)(s+a+1))", sp.simplify(Gyd - claim_yd) == 0, f"derived {Gyd}")
c.check("Gur from loop equations equals a(s-1)(s+1)/(s+a+1)", sp.simplify(Gur - claim_ur) == 0, f"derived {Gur}")
c.check("Gud from loop equations equals -a/(s+a+1)", sp.simplify(Gud - claim_ud) == 0, f"derived {Gud}")

# --- Poles (exact) ---
den_yd = sp.Poly(sp.fraction(sp.cancel(Gyd))[1], s)
roots_yd = sp.roots(den_yd)
c.check("Gyd has a pole at s=+1 for all a>0", any(sp.simplify(r - 1) == 0 for r in roots_yd), f"roots {roots_yd}")
den_yr = sp.Poly(sp.fraction(sp.cancel(Gyr))[1], s)
roots_yr = list(sp.roots(den_yr).keys())
c.check("Gyr has single pole -(a+1) (stable for a>0)",
        len(roots_yr) == 1 and sp.simplify(roots_yr[0] + a + 1) == 0, f"roots {roots_yr}")
for nm, G in [("Gur", Gur), ("Gud", Gud)]:
    rts = list(sp.roots(sp.Poly(sp.fraction(sp.cancel(G))[1], s)).keys())
    c.check(f"{nm} poles only at -(a+1) (unstable mode hidden)", all(sp.simplify(r + a + 1) == 0 for r in rts), f"{rts}")
num_ur, den_ur = sp.fraction(sp.cancel(Gur))
c.check("Gur improper (deg num > deg den)", sp.degree(num_ur, s) > sp.degree(den_ur, s),
        f"deg num {sp.degree(num_ur, s)}, deg den {sp.degree(den_ur, s)}")

# --- Partial fractions & impulse response via sympy apart / inverse Laplace ---
apart_yd = sp.apart(Gyd, s)
claim_pf = (1 / (a + 2)) * (1 / (s - 1) - 1 / (s + a + 1))
c.check("partial-fraction expansion matches", sp.simplify(apart_yd - claim_pf) == 0, f"apart {apart_yd}")
def _canon(e):
    e = e.subs(sp.Heaviside(t), 1)
    return e.replace(sp.exp, lambda arg: sp.exp(sp.expand(sp.cancel(arg))))


g_yd = _canon(sp.inverse_laplace_transform(Gyd, s, t))
claim_g = (sp.exp(t) - sp.exp(-(a + 1) * t)) / (a + 2)
c.check("impulse response g_yd(t) matches (inverse Laplace)",
        sp.simplify(g_yd - claim_g) == 0,
        f"{g_yd}")

# --- Steady-state gain and limiting cases ---
c.check("Gyr(0) = a/(a+1)", sp.simplify(Gyr.subs(s, 0) - a / (a + 1)) == 0, f"{sp.simplify(Gyr.subs(s, 0))}")
c.check("limit a->0: Gyd -> P (open-loop plant)", sp.simplify(sp.limit(Gyd, a, 0) - P) == 0, f"{sp.limit(Gyd, a, 0)}")
c.check("limit a->inf: Gyr -> 1", sp.limit(Gyr, a, sp.oo) == 1, f"{sp.limit(Gyr, a, sp.oo)}")
c.check("limit a->inf: Gyd*(a) -> 1/(s-1) (unstable mode survives at all gains, just scaled)",
        sp.simplify(sp.limit(Gyd * a, a, sp.oo) - 1 / (s - 1)) == 0, f"{sp.limit(Gyd * a, a, sp.oo)}")

# --- Dense frequency-grid comparison for random a (numerical, independent of sympy symbolic) ---
rng = np.random.default_rng(49)
w = np.logspace(-3, 3, 100_000)
jw = 1j * w
max_err = 0.0
for av in np.concatenate([rng.uniform(0.01, 100, 200), [1e-4, 1e4]]):
    Pn = 1 / (jw**2 - 1)
    Cn = av * (jw - 1)
    L = Pn * Cn
    e1 = np.max(np.abs(L / (1 + L) - av / (jw + av + 1)))
    e2 = np.max(np.abs(Pn / (1 + L) - 1 / ((jw - 1) * (jw + av + 1))) / np.abs(1 / ((jw - 1) * (jw + av + 1))))
    max_err = max(max_err, e1, e2)
c.check("dense frequency grid (1e5 pts, 202 random a) matches Gyr, Gyd", max_err < 1e-9, f"max err {max_err:.2e}")

# --- State-space (time domain) internal stability: y'' = y + u + d, u = a(r' - y') - a(r - y) ---
eig_ok = True
for av in rng.uniform(0.01, 100, 300):
    A = np.array([[0.0, 1.0], [1.0 + av, -av]])
    ev = np.sort(np.linalg.eigvals(A).real)
    eig_ok &= np.allclose(ev, [-(av + 1), 1.0], rtol=1e-9, atol=1e-9)
c.check("closed-loop state matrix eigenvalues {1, -(a+1)} for 300 random a (unstable)", eig_ok, "")

# Simulate impulse in d (y(0)=0, y'(0+)=1) and compare with claimed g_yd
for av in [0.5, 3.0, 20.0]:
    tt = np.linspace(0, 5, 2001)
    sol_ivp = solve_ivp(lambda tau, x: [x[1], (1 + av) * x[0] - av * x[1]], (0, 5), [0.0, 1.0],
                        t_eval=tt, rtol=1e-11, atol=1e-13)
    g = (np.exp(tt) - np.exp(-(av + 1) * tt)) / (av + 2)
    err = np.max(np.abs(sol_ivp.y[0] - g))
    c.check(f"simulated d-impulse response matches g_yd (a={av})", err < 1e-6, f"max err {err:.2e}, y(5)={sol_ivp.y[0][-1]:.3f}")
    c.check(f"d-impulse response grows unboundedly (a={av})", sol_ivp.y[0][-1] > 10 * sol_ivp.y[0][200],
            f"y(0.5)={sol_ivp.y[0][200]:.4f}, y(5)={sol_ivp.y[0][-1]:.4f}")

# Reference step (r=1 for t>0): exact zero-IC response via inverse Laplace should be bounded
yr_step = _canon(sp.inverse_laplace_transform(Gyr / s, s, t))
c.check("r-step response = a/(a+1)(1-e^{-(a+1)t}) (bounded)",
        sp.simplify(yr_step - a / (a + 1) * (1 - sp.exp(-(a + 1) * t))) == 0, f"{yr_step}")
# Small initial-condition perturbation under r-only drive grows (hidden mode)
av = 5.0
pert = solve_ivp(lambda tau, x: [x[1], (1 + av) * x[0] - av * x[1]], (0, 10), [1e-6, 0.0], rtol=1e-11, atol=1e-15)
c.check("tiny IC perturbation (1e-6) diverges with r=0, d=0", abs(pert.y[0][-1]) > 1e-2, f"y(10)={pert.y[0][-1]:.3e}")

# Time-constant / bandwidth claim: |Gyr(j(a+1))| = |Gyr(0)|/sqrt(2)
for av in [0.3, 2.0, 50.0]:
    ratio = abs(av / (1j * (av + 1) + av + 1)) / (av / (av + 1))
    c.check(f"bandwidth = a+1 (a={av})", abs(ratio - 1 / np.sqrt(2)) < 1e-12, f"ratio {ratio:.6f}")

c.finish()
