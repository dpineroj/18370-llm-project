"""Verify 1.55.medium: y = 1 - 9e^{-2t} + 8e^{-3t}, min -11/16 at ln(4/3); MP: y = 1 + 3e^{-2t} - 4e^{-3t}, peak 5/4 at ln 2."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import signal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.55.medium")
s, t = sp.symbols("s t")
tp = sp.symbols("t", positive=True)

G = 6 * (-s + 1) / (s**2 + 5 * s + 6)
Gmp = 6 * (s + 1) / (s**2 + 5 * s + 6)
y_claim = 1 - 9 * sp.exp(-2 * t) + 8 * sp.exp(-3 * t)
ymp_claim = 1 + 3 * sp.exp(-2 * t) - 4 * sp.exp(-3 * t)

# --- Exact forward check: Laplace transform of claimed y equals G/s ---
Ly = sp.laplace_transform(y_claim, t, s, noconds=True)
c.check("L{y_claim} == G(s)/s (exact)", sp.simplify(Ly - G / s) == 0, f"{sp.simplify(Ly)}")
Lymp = sp.laplace_transform(ymp_claim, t, s, noconds=True)
c.check("L{ymp_claim} == Gmp(s)/s (exact)", sp.simplify(Lymp - Gmp / s) == 0, f"{sp.simplify(Lymp)}")

# --- Independent numeric step via scipy (state-space LTI) on dense grid ---
tt = np.linspace(0, 10, 200_001)
_, yn = signal.step(signal.lti([-6, 6], [1, 5, 6]), T=tt)
_, ympn = signal.step(signal.lti([6, 6], [1, 5, 6]), T=tt)
yc = 1 - 9 * np.exp(-2 * tt) + 8 * np.exp(-3 * tt)
ympc = 1 + 3 * np.exp(-2 * tt) - 4 * np.exp(-3 * tt)
c.check("scipy step(G) matches claim on 2e5-pt grid", np.max(np.abs(yn - yc)) < 1e-8, f"max err {np.max(np.abs(yn - yc)):.2e}")
c.check("scipy step(Gmp) matches claim on 2e5-pt grid", np.max(np.abs(ympn - ympc)) < 1e-8, f"max err {np.max(np.abs(ympn - ympc)):.2e}")

# --- Initial value/slope via initial value theorem (independent of time formula) ---
c.check("y(0+) = lim s*G/s = 0", sp.limit(G, s, sp.oo) == 0, "")
c.check("ydot(0+) = lim s*G = -6", sp.limit(s * G, s, sp.oo) == -6, f"{sp.limit(s * G, s, sp.oo)}")
c.check("ymp_dot(0+) = lim s*Gmp = +6", sp.limit(s * Gmp, s, sp.oo) == 6, f"{sp.limit(s * Gmp, s, sp.oo)}")
c.check("numeric initial slope of G step ~ -6", abs((yn[1] - yn[0]) / (tt[1] - tt[0]) + 6) < 1e-2,
        f"{(yn[1] - yn[0]) / (tt[1] - tt[0]):.5f}")

# --- Extremum of G response: exact (sympy solve) and numeric argmin ---
yt = y_claim.subs(t, tp)
crit = sp.solve(sp.diff(yt, tp), tp)
c.check("unique critical point at t = ln(4/3)", len(crit) == 1 and sp.simplify(crit[0] - sp.log(sp.Rational(4, 3))) == 0, f"{crit}")
ymin = sp.nsimplify(sp.simplify(yt.subs(tp, sp.log(sp.Rational(4, 3)))))
c.check("y_min = -11/16 exactly", ymin == sp.Rational(-11, 16), f"{ymin}")
i = int(np.argmin(yn))
c.check("numeric argmin/min match (t~0.2877, y~-0.6875)",
        abs(tt[i] - np.log(4 / 3)) < 1e-3 and abs(yn[i] + 11 / 16) < 1e-8, f"t={tt[i]:.5f}, y={yn[i]:.8f}")
c.check("G response monotone increasing after min (numeric)", np.all(np.diff(yn[i + 1:]) > -1e-14), "")
c.check("G response never exceeds 1 (no overshoot): y-1 = e^{-3t}(8-9e^t) < 0 for t>=0 exactly",
        sp.simplify((yt - 1) - sp.exp(-3 * tp) * (8 - 9 * sp.exp(tp))) == 0 and np.max(yn) < 1, f"max y {np.max(yn):.8f}")

# --- Peak of MP response ---
ympt = ymp_claim.subs(t, tp)
critmp = sp.solve(sp.diff(ympt, tp), tp)
c.check("MP unique critical point at t = ln 2", len(critmp) == 1 and sp.simplify(critmp[0] - sp.log(2)) == 0, f"{critmp}")
ypk = sp.nsimplify(sp.simplify(ympt.subs(tp, sp.log(2))))
c.check("MP peak = 5/4 exactly (25% overshoot)", ypk == sp.Rational(5, 4), f"{ypk}")
j = int(np.argmax(ympn))
c.check("numeric MP peak", abs(tt[j] - np.log(2)) < 1e-3 and abs(ympn[j] - 1.25) < 1e-8, f"t={tt[j]:.5f}, y={ympn[j]:.8f}")
c.check("MP never goes negative (right direction from start)", np.min(ympn) >= -1e-12, f"min {np.min(ympn):.3e}")

# --- Shared properties ---
c.check("same poles {-2,-3}", set(sp.roots(sp.Poly(s**2 + 5 * s + 6, s)).keys()) == {-2, -3}, "")
c.check("DC gain G(0)=Gmp(0)=1", G.subs(s, 0) == 1 and Gmp.subs(s, 0) == 1, "")
c.check("zero of G at +1, of Gmp at -1", sp.solve(sp.numer(sp.together(G)), s) == [1] and sp.solve(sp.numer(sp.together(Gmp)), s) == [-1], "")
undershoot_percent = sp.Rational(11, 16) * 100
c.check("undershoot fraction 11/16 = 68.75%", undershoot_percent == sp.Rational(6875, 100), "")

# --- Limiting cases ---
c.check("final value (FVT) lim_{s->0} s*G/s = 1", sp.limit(G, s, 0) == 1, "")
c.check("y(t) -> 1 as t->inf (claim)", sp.limit(y_claim, t, sp.oo) == 1 and abs(yn[-1] - 1) < 1e-7, f"y(10)={yn[-1]:.9f}")

# --- Random falsification: general family k(z - s)/((s+2)(s+3)) normalised; slope sign follows zero sign ---
rng = np.random.default_rng(55)
ok = True
for z in rng.uniform(-5, 5, 300):
    if abs(z) < 1e-3:
        continue
    k = 6 / z  # DC gain 1
    _, yy = signal.step(signal.lti([-k, k * z], [1, 5, 6]), T=np.linspace(0, 0.01, 101))
    ok &= np.sign(yy[5]) == np.sign(-k)  # initial slope = -k: negative iff z>0 (RHP zero)
c.check("300 random zeros: wrong-way start iff zero in RHP", ok, "")

c.finish()
