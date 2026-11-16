"""Verify 1.7.easy: all input->signal transfer functions of Figure 11.1, with signs.

Loop (from the figure): e = F r - y, u = C e, nu = u + d, eta = P nu, y = eta + n.
Claimed table (S = 1/(1+PC)):
  r->e F S, r->u F C S, r->nu F C S, r->eta F P C S, r->y F P C S
  d->e -P S, d->u -P C S, d->nu S, d->eta P S, d->y P S
  n->e -S, n->u -C S, n->nu -C S, n->eta -P C S, n->y S
"""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.7.easy")
P, C, F, r, d, n = sp.symbols("P C F r d n")
e, u, nu, eta, y = sp.symbols("e u nu eta y")
sol = sp.solve([sp.Eq(e, F * r - y), sp.Eq(u, C * e), sp.Eq(nu, u + d),
                sp.Eq(eta, P * nu), sp.Eq(y, eta + n)], [e, u, nu, eta, y], dict=True)[0]
S = 1 / (1 + P * C)
claim = {
    ("r", "e"): F * S, ("r", "u"): F * C * S, ("r", "nu"): F * C * S,
    ("r", "eta"): F * P * C * S, ("r", "y"): F * P * C * S,
    ("d", "e"): -P * S, ("d", "u"): -P * C * S, ("d", "nu"): S,
    ("d", "eta"): P * S, ("d", "y"): P * S,
    ("n", "e"): -S, ("n", "u"): -C * S, ("n", "nu"): -C * S,
    ("n", "eta"): -P * C * S, ("n", "y"): S,
}
inputs = {"r": r, "d": d, "n": n}
signals = {"e": e, "u": u, "nu": nu, "eta": eta, "y": y}
ok_sym = all(sp.simplify(sp.diff(sol[signals[s]], inputs[i]) - tf) == 0 for (i, s), tf in claim.items())
c.check("symbolic: all 15 signed transfer functions match the table", ok_sym)

# Independent numeric route: random rational P, C, F at random complex s; solve M x = B w.
rng = np.random.default_rng(7)
worst = 0.0
for _ in range(50):
    s = complex(rng.normal(), rng.normal())
    def rand_tf():
        num = rng.normal(size=rng.integers(1, 3))
        den = np.r_[1.0, rng.normal(size=rng.integers(1, 4))]
        return np.polyval(num, s) / np.polyval(den, s)
    Pv, Cv, Fv = rand_tf(), rand_tf(), rand_tf()
    # unknowns [e, u, nu, eta, y]; inputs [r, d, n]
    M = np.array([[1, 0, 0, 0, 1], [-Cv, 1, 0, 0, 0], [0, -1, 1, 0, 0],
                  [0, 0, -Pv, 1, 0], [0, 0, 0, -1, 1]], dtype=complex)
    B = np.array([[Fv, 0, 0], [0, 0, 0], [0, 1, 0], [0, 0, 0], [0, 0, 1]], dtype=complex)
    G = np.linalg.solve(M, B)
    sub = {P: Pv, C: Cv, F: Fv}
    for (i, sname), tf in claim.items():
        val = complex(tf.subs(sub))
        got = G[list(signals).index(sname), list(inputs).index(i)]
        worst = max(worst, abs(got - val) / max(1.0, abs(val)))
c.check("numeric: 50 random (P, C, F, s) draws agree with the table", worst < 1e-10, f"{worst:.1e}")

# Exact matches to the four expressions (sign included, no F factor).
targets = {"1/(1+PC)": S, "P/(1+PC)": P * S, "C/(1+PC)": C * S, "PC/(1+PC)": P * C * S}
exact = {k: sorted(f"{i}->{s}" for (i, s), tf in claim.items() if sp.simplify(tf - v) == 0)
         for k, v in targets.items()}
c.check("exact matches: 1/(1+PC) = {d->nu, n->y}", exact["1/(1+PC)"] == ["d->nu", "n->y"])
c.check("exact matches: P/(1+PC) = {d->eta, d->y}", exact["P/(1+PC)"] == ["d->eta", "d->y"])
c.check("exact matches: C/(1+PC) = none (only -C/(1+PC) from n, FC/(1+PC) from r)",
        exact["C/(1+PC)"] == [])
c.check("exact matches: PC/(1+PC) = none (only -PC/(1+PC) from d->u, n->eta)",
        exact["PC/(1+PC)"] == [])
c.finish()
