"""Verify 1.9.hard: (a) a<10; (b) small gain with P=1/s gives |a|<10; (c) P=1/(s+100) gives -210<a<10."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.9.hard")
s, a, d, K = sp.symbols("s a delta K", real=True)
rng = np.random.default_rng(909)
w = np.concatenate(([0.0], np.logspace(-5, 6, 200_000)))


def hinf_grid(num, den):
    v = np.abs(np.polyval(num, 1j * w) / np.polyval(den, 1j * w))
    return float(v.max())


# ---------------- (a) exact internal stability ----------------
P = 1 / (s - a)
C = sp.Integer(10)
chi = sp.Poly(sp.numer(sp.together(1 + P * C)), s)
root = sp.solve(chi.as_expr(), s)
c.check("(a) characteristic polynomial is s - a + 10 (single root a-10)",
        sp.simplify(chi.as_expr() - (s - a + 10)) == 0 and len(root) == 1 and sp.simplify(root[0] - (a - 10)) == 0,
        f"chi={chi.as_expr()}, roots={root}")
reg = sp.solve_univariate_inequality(root[0] < 0, a, relational=False)
c.check("(a) exact stability set equals open interval (-oo, 10)", reg == sp.Interval.open(-sp.oo, 10), f"{reg}")

gof = [1 / (1 + P * C), P / (1 + P * C), C / (1 + P * C), P * C / (1 + P * C)]
dens = [sp.factor(sp.denom(sp.cancel(sp.together(g)))) for g in gof]
c.check("(a) all four Gang-of-Four denominators are (s - a + 10) up to sign",
        all(sp.simplify(sp.Poly(dd, s).monic().as_expr() - (s - a + 10)) == 0 for dd in dens), f"{dens}")
T10 = sp.cancel(gof[3].subs(a, 10))
c.check("(a) endpoint a=10 excluded exactly: T has a pole at s=0",
        sp.solve(sp.denom(T10), s) == [0], f"T|a=10 = {T10}")
ok_sim = []
for av in [-300.0, -10.0, 0.0, 9.9, 10.1, 30.0]:
    xT = float(expm(np.array([[av - 10.0]]) * 5.0)[0, 0])
    ok_sim.append((xT < 1.0) == (av < 10))
c.check("(a) time-domain state transition decays iff a<10 (sampled a)", all(ok_sim), f"{ok_sim}")

# ---------------- (b) nominal P = 1/s ----------------
P0 = 1 / s
c.check("(b) 1/(s-a) == P0/(1 - a P0) exactly (feedback-type parameter perturbation)",
        sp.simplify(P0 / (1 - a * P0) - 1 / (s - a)) == 0, "")
G0 = sp.cancel(P0 / (1 + P0 * C))
c.check("(b) map seen by delta (P0 S0) equals 1/(s+10)", sp.simplify(G0 - 1 / (s + 10)) == 0, f"{G0}")
n0 = hinf_grid([1.0], [1.0, 10.0])
c.check("(b) ||1/(s+10)||_inf on 2e5-point grid equals 0.1", abs(n0 - 0.1) < 1e-9, f"{n0:.12f}")
a0s = rng.uniform(-300, 9.9, 40)
errs = [abs(hinf_grid([1.0], [1.0, 10.0 - a0]) - 1 / (10 - a0)) * (10 - a0) for a0 in a0s]
c.check("(b) ||1/(s+10-a0)||_inf = 1/(10-a0) for 40 random a0<10", max(errs) < 1e-8, f"max rel err {max(errs):.2e}")
# loop gain margin: min |1 - delta G0(jw)| > 0 for |delta|<10
mins = [np.min(np.abs(1 - dv / (1j * w + 10))) for dv in [-9.999, -5, 5, 9.999]]
c.check("(b) |1 - delta G0(jw)| bounded away from 0 for |delta|<10 (grid)", min(mins) > 0, f"{mins}")
# dynamic perturbations: random stable Delta with ||Delta||<10 never destabilize (small gain genuine)
bad = 0
for _ in range(300):
    kind = rng.integers(3)
    gain = 10 * rng.uniform(0.0, 0.9999)
    b = 10 ** rng.uniform(-3, 3)
    if kind == 0:
        num, den = [gain * rng.choice([-1, 1])], [1.0]
    elif kind == 1:
        num, den = list(gain * rng.choice([-1, 1]) * np.array([1.0, -b])), [1.0, b]
    else:
        num, den = [gain * b * rng.choice([-1, 1])], [1.0, b]
    # closed loop with w = Delta x: (s+10) den - num
    poly = np.polysub(np.polymul([1.0, 10.0], den), num)
    if np.max(np.roots(poly).real) >= 0:
        bad += 1
c.check("(b) 300 random stable dynamic Delta, ||Delta||<10: all closed loops stable", bad == 0, f"bad={bad}")
c.check("(b) norm bound 10 not improvable: delta=+10 gives exact pole at 0",
        sp.solve((s + 10 - 10), s) == [0], "")
c.check("(b) claimed interval |a|<10 is exactly (-10,10)",
        sp.solve_univariate_inequality(sp.Abs(a) < 10, a, relational=False) == sp.Interval.open(-10, 10), "")
sweep = np.linspace(-9.999, 9.999, 20001)
c.check("(b) every a in (-10,10) exactly stable (pole a-10<0) -> bound is sound", np.all(sweep - 10 < 0), "")
conservative_a = -50
c.check("(b) conservatism: a=-50 is outside small-gain set yet stable", (conservative_a - 10 < 0) and not (abs(conservative_a) < 10), "")

# ---------------- (c) nominal P = 1/(s+100) ----------------
P1 = 1 / (s + 100)
c.check("(c) 1/(s-a) == P1/(1 - (a+100) P1) exactly",
        sp.simplify(P1 / (1 - (a + 100) * P1) - 1 / (s - a)) == 0, "")
G1 = sp.cancel(P1 / (1 + P1 * C))
c.check("(c) P1 S1 = 1/(s+110)", sp.simplify(G1 - 1 / (s + 110)) == 0, f"{G1}")
n1 = hinf_grid([1.0], [1.0, 110.0])
c.check("(c) ||1/(s+110)||_inf on grid = 1/110", abs(n1 - 1 / 110) < 1e-10, f"{n1:.12f}")
regc = sp.solve_univariate_inequality(sp.Abs(a + 100) * sp.Rational(1, 110) < 1, a, relational=False)
c.check("(c) small-gain set from independent norm equals open (-210, 10)", regc == sp.Interval.open(-210, 10), f"{regc}")
c.check("(c) endpoint a=10 (delta=110) gives exact pole at 0; a=-210 is actually stable (pole -220)",
        sp.solve(s + 110 - 110, s) == [0] and sp.solve(s - (-210) + 10, s) == [-220], "")
c.check("(c) set (c) strictly contains set (b), both inside exact set (-oo,10)",
        sp.Interval.open(-10, 10).is_subset(regc) and regc != sp.Interval.open(-10, 10) and regc.is_subset(reg), "")

# ---------------- exact one-sided real condition, general K ----------------
a0 = sp.symbols("a0", real=True)
polyK = sp.numer(sp.together(1 + K / (s - a0 - d)))
rootK = sp.solve(polyK, s)[0]
c.check("general C=K: real-delta exact condition is delta < K - a0 (units: rate scales with K)",
        sp.simplify(rootK - (a0 + d - K)) == 0, f"root={rootK}")
# Limiting cases
lim_hi = sp.limit(10 - a0, a0, 10, "-")
c.check("limit a0 -> 10^-: small-gain radius -> 0 (nominal marginal)", lim_hi == 0, f"{lim_hi}")
upper_endpoints = [float(a0v + (10 - a0v)) for a0v in [-1e4, -100, 0, 9]]
c.check("limit: upper endpoint equals exact 10 for every nominal a0<10", np.allclose(upper_endpoints, 10), f"{upper_endpoints}")
# time scaling sanity: scale s -> kappa s, a and gain scale by kappa, bound scales by kappa
kap = 7.3
nk = hinf_grid([1.0], [1.0, kap * 10.0])
c.check("units: time-scaling by kappa multiplies admissible |delta| radius by kappa", abs(1 / nk - kap * 10) < 1e-6, f"{1/nk}")

c.finish()
