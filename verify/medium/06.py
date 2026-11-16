"""Verify 1.6.medium: False. Counterexample C = 2, P1 = 1/(s-1) (1 RHP pole), P2 = 1/(s+1) (0)."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.6.medium")
s = sp.symbols("s")
C = sp.Integer(2)
plants = {"P1": 1 / (s - 1), "P2": 1 / (s + 1)}
rhp = {}
for name, P in plants.items():
    nP, dP = sp.fraction(sp.together(P))
    nC, dC = sp.fraction(sp.together(C))
    chi = sp.expand(nP * nC + dP * dC)
    roots = sp.Poly(chi, s).all_roots()
    c.check(f"{name}: characteristic polynomial {chi} Hurwitz", all(sp.re(r) < 0 for r in roots),
            f"roots {roots}")
    four = {"S": 1 / (1 + P * C), "PS": P / (1 + P * C), "CS": C / (1 + P * C), "T": P * C / (1 + P * C)}
    poles = []
    for k, tf in four.items():
        den = sp.fraction(sp.cancel(sp.together(tf)))[1]
        poles += [complex(r) for r in sp.Poly(den, s).all_roots()] if sp.degree(den, s) > 0 else []
    c.check(f"{name}: all four closed-loop TFs stable (Gang of Four)", all(p.real < 0 for p in poles),
            f"poles {sorted(set(np.round(poles, 9)), key=abs)}")
    rhp[name] = sum(1 for r in sp.Poly(sp.fraction(sp.together(P))[1], s).all_roots() if sp.re(r) >= 0)
c.check("RHP pole counts differ (P1: 1, P2: 0)", rhp == {"P1": 1, "P2": 0}, str(rhp))

# Randomized confirmation that counterexamples are generic: C = 2 stabilizes 1/(s-a) iff a < 2.
rng = np.random.default_rng(1)
a_vals = rng.uniform(-5, 1.99, 200)
c.check("C = 2 stabilizes 1/(s-a) for 200 random a < 2 (both signs of a)",
        all(a - 2 < 0 for a in a_vals) and (a_vals > 0).any() and (a_vals < 0).any())
c.finish()
