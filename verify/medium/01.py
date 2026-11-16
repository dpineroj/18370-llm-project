"""Verify 1.1.medium: sup|u'| is only a seminorm; |u(0)|+sup|u'|, max{sup|u|,sup|u'|}, sup|u|+sup|u'| are norms on C_b^1."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.1.medium")
rng = np.random.default_rng(12345)

# ---------------- grid and signal library (values + analytic derivatives) ----------------
T = 200.0
t = np.linspace(-T, T, 20001)  # contains t = 0 exactly (index 10000)
i0 = int(np.argmin(np.abs(t)))
assert t[i0] == 0.0


def rand_signal():
    """Return (u, du) arrays for a random C_b^1 signal with analytic derivative."""
    kind = rng.integers(0, 8)
    a = rng.normal() * 10 ** rng.uniform(-3, 2)
    if kind == 0:  # constant
        return a * np.ones_like(t), np.zeros_like(t)
    if kind == 1:  # tanh(t/L), possibly large L, u(0)=0
        L = 10 ** rng.uniform(-1, 6)
        s = t / L
        e = np.exp(-2 * np.abs(s))  # sech^2(s) = 4e/(1+e)^2 without overflow
        return a * np.tanh(s), a / L * 4 * e / (1 + e) ** 2
    if kind == 2:  # sum of oscillations
        u = np.zeros_like(t); du = np.zeros_like(t)
        for _ in range(rng.integers(1, 5)):
            w, ph, A = rng.uniform(0.01, 5), rng.uniform(0, 2 * np.pi), rng.normal()
            u += A * np.sin(w * t + ph); du += A * w * np.cos(w * t + ph)
        return a * u, a * du
    if kind == 3:  # Gaussian bump, possibly centred away from 0 (u(0) ~ 0)
        m, s = rng.uniform(-100, 100), 10 ** rng.uniform(-0.5, 1.5)
        g = np.exp(-((t - m) / s) ** 2)
        return a * g, a * g * (-2 * (t - m) / s ** 2)
    if kind == 4:  # arctan ramp
        L = 10 ** rng.uniform(-1, 4)
        return a * np.arctan(t / L), a / L / (1 + (t / L) ** 2)
    if kind == 5:  # sin(wt) with u(0)=0
        w = 10 ** rng.uniform(-3, 1)
        return a * np.sin(w * t), a * w * np.cos(w * t)
    if kind == 6:  # constant + small oscillation
        b, w = rng.normal(), rng.uniform(0.1, 3)
        return a * (b + 1e-3 * np.cos(w * t)), a * (-1e-3 * w * np.sin(w * t))
    # kind 7: 1/(1+t^2) shifted down so u(0)=0
    return a * (1 / (1 + t ** 2) - 1), a * (-2 * t / (1 + t ** 2) ** 2)


N = {
    "sup|u'|": lambda u, du: np.max(np.abs(du)),
    "|u(0)|+sup|u'|": lambda u, du: abs(u[i0]) + np.max(np.abs(du)),
    "max{sup|u|,sup|u'|}": lambda u, du: max(np.max(np.abs(u)), np.max(np.abs(du))),
    "sup|u|+sup|u'|": lambda u, du: np.max(np.abs(u)) + np.max(np.abs(du)),
}
claimed_norm = {"sup|u'|": False, "|u(0)|+sup|u'|": True,
                "max{sup|u|,sup|u'|}": True, "sup|u|+sup|u'|": True}

M = 300
sig = [rand_signal() for _ in range(M)]
# deterministic edge cases appended
edge = [
    (np.ones_like(t), np.zeros_like(t)),
    (-3.7 * np.ones_like(t), np.zeros_like(t)),
    (np.tanh(t / 1e6), 1e-6 / np.cosh(t / 1e6) ** 2),
    (np.sin(t), np.cos(t)),
    (1e-9 * np.cos(0.5 * t), -0.5e-9 * np.sin(0.5 * t)),
]
sig += edge
zero = (np.zeros_like(t), np.zeros_like(t))

for name, f in N.items():
    vals = np.array([f(u, du) for u, du in sig])
    # nonnegativity
    c.check(f"{name}: nonnegative on {len(sig)} signals", np.all(vals >= 0), f"min={vals.min():.3e}")
    # N(0)=0
    c.check(f"{name}: N(0)=0", f(*zero) == 0.0)
    # homogeneity
    worst = 0.0
    for (u, du) in sig:
        for a in (rng.normal() * 10 ** rng.uniform(-3, 3), -1.0, 0.0, -rng.uniform(1, 50)):
            lhs, rhs = f(a * u, a * du), abs(a) * f(u, du)
            worst = max(worst, abs(lhs - rhs) / max(1e-300, abs(rhs), abs(lhs)) if (lhs or rhs) else 0.0)
    c.check(f"{name}: homogeneity N(a u)=|a|N(u)", worst < 1e-12, f"max rel err={worst:.2e}")
    # triangle inequality on random pairs (also pairs u, -u + small and u, constant)
    viol = -np.inf
    for _ in range(600):
        i, j = rng.integers(0, len(sig), 2)
        (u, du), (v, dv) = sig[i], sig[j]
        if rng.random() < 0.3:  # near-cancelling pair
            v, dv = -u + 1e-3 * v, -du + 1e-3 * dv
        lhs = f(u + v, du + dv); rhs = f(u, du) + f(v, dv)
        viol = max(viol, (lhs - rhs) / max(1.0, rhs))
    c.check(f"{name}: triangle inequality on 600 pairs", viol <= 1e-12, f"max (lhs-rhs)/scale={viol:.2e}")
    # definiteness on sampled nonzero signals
    nz = [k for k, (u, du) in enumerate(sig) if np.max(np.abs(u)) > 0]
    zero_on_nonzero = [k for k in nz if N[name](*sig[k]) == 0.0]
    if claimed_norm[name]:
        c.check(f"{name}: positive on every sampled nonzero signal", len(zero_on_nonzero) == 0,
                f"{len(zero_on_nonzero)} of {len(nz)} nonzero signals gave 0")
    else:
        c.check(f"{name}: some sampled nonzero signal gives 0 (definiteness fails)", len(zero_on_nonzero) > 0,
                f"{len(zero_on_nonzero)} of {len(nz)} nonzero signals gave 0")

# edge: tanh(t/L), L=1e6 -> |u(0)|+sup|u'| = 1e-6 > 0 (small but positive)
u, du = edge[2]
v = N["|u(0)|+sup|u'|"](u, du)
c.check("|u(0)|+sup|u'| on tanh(t/1e6) equals 1e-6 (>0)", abs(v - 1e-6) < 1e-15 and v > 0, f"value={v:.3e}")

# ---------------- exact (sympy) checks ----------------
ts = sp.symbols("t", real=True)
# (1) counterexample: u = 1
u1 = sp.Integer(1)
du1 = sp.diff(u1, ts)
c.check("sympy: u=1 is nonzero, bounded, C^1 with bounded u'", u1 != 0 and du1 == 0)
c.check("sympy: |u'(t)| of u=1 is identically 0, so sup|u'| = 0 although u != 0",
        sp.Abs(du1) == 0 and sp.Abs(u1) == 1)
# seminorm properties for sup|u'| hold (it IS a seminorm) - checked numerically above.

# (2) definiteness: |u(0)| + sup|u'| = 0 -> u' == 0 and u(0) = 0 -> u == 0
uf = sp.Function("u")
sol = sp.dsolve(sp.Eq(uf(ts).diff(ts), 0), uf(ts), ics={uf(0): 0})
c.check("sympy: u'=0 with u(0)=0 forces u=0", sp.simplify(sol.rhs) == 0, f"sol={sol}")
# without u(0)=0 the kernel of sup|u'| is the constants (confirming (1) is only a seminorm)
sol_free = sp.dsolve(sp.Eq(uf(ts).diff(ts), 0), uf(ts))
c.check("sympy: kernel of sup|u'| = constants (nonzero allowed)", sol_free.rhs.free_symbols - {ts} != set(),
        f"sol={sol_free}")
# (3),(4): sup|u|=0 forces u==0 pointwise; each functional >= sup|u|
a_, b_, s_ = sp.symbols("a b s", nonnegative=True)  # a = sup|u|, b = sup|u'|
# case split b >= a (b = a+s) and a >= b (a = b+s): max(a,b) - a >= 0 in both cases
d1 = sp.simplify(sp.Max(a_, a_ + s_) - a_)
d2 = sp.simplify(sp.Max(b_ + s_, b_) - (b_ + s_))
c.check("sympy: max(a,b) >= a for a,b >= 0 (so (3)=0 => sup|u|=0 => u=0)",
        d1.is_nonnegative is True and d2.is_nonnegative is True, f"d1={d1}, d2={d2}")
c.check("sympy: a+b >= a for a,b >= 0 (so (4)=0 => sup|u|=0 => u=0)",
        sp.simplify(a_ + b_ - a_).is_nonnegative is True)

# numeric cross-check: (3),(4) dominate sup|u|, (2) dominates |u(0)|
dom_ok = all(N["max{sup|u|,sup|u'|}"](u, du) >= np.max(np.abs(u)) and
             N["sup|u|+sup|u'|"](u, du) >= np.max(np.abs(u)) and
             N["|u(0)|+sup|u'|"](u, du) >= abs(u[i0]) for u, du in sig)
c.check("numeric: (3),(4) >= sup|u| and (2) >= |u(0)| on all samples", dom_ok)

# (2) also bounds sup over grid via mean-value: |u(t)| <= |u(0)| + |t| sup|u'|  (consistency of definiteness argument)
mv_ok = all(np.all(np.abs(u) <= abs(u[i0]) + np.abs(t) * np.max(np.abs(du)) + 1e-9 * (1 + np.max(np.abs(u))))
            for u, du in sig)
c.check("numeric: |u(t)| <= |u(0)| + |t| sup|u'| on all samples (underpins (2) definiteness)", mv_ok)

c.finish()
