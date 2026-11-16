"""Verify 1.10.medium: design for P = 3/(s-4), ramp tracking, internal stability.

Claimed design: C(s) = (7 s^2 + 3 s + 1) / (3 s^2); closed-loop poles -1, -1, -1.
"""

import pathlib
import sys

import control
import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.10.medium")
s = sp.symbols("s")
P = 3 / (s - 4)
C = (7 * s**2 + 3 * s + 1) / (3 * s**2)

nC, dC = sp.fraction(sp.together(C))
c.check("controller proper (deg num <= deg den) and real-rational",
        sp.degree(nC, s) <= sp.degree(dC, s))
chi = sp.expand(3 * nC + (s - 4) * dC)
c.check("characteristic polynomial = 3 (s+1)^3", sp.expand(chi - 3 * (s + 1) ** 3) == 0, str(chi))
c.check("no common factor between P and C (no cancellation)",
        sp.gcd(sp.Integer(3) * dC, (s - 4) * nC) == 1 or sp.degree(sp.gcd(3 * dC, (s - 4) * nC), s) == 0)

four = {"S": 1 / (1 + P * C), "PS": P / (1 + P * C), "CS": C / (1 + P * C), "T": P * C / (1 + P * C)}
all_ok = True
for name, tf in four.items():
    den = sp.fraction(sp.cancel(sp.together(tf)))[1]
    roots = sp.Poly(den, s).all_roots()
    all_ok &= all(sp.re(r) < 0 for r in roots)
c.check("Gang of Four all stable (poles only at -1)", all_ok)

E = sp.cancel(four["S"] / s**2)
c.check("final value of e for r = t: lim s E(s) = 0", sp.limit(s * E, s, 0) == 0, f"E = {E}")

# Simulation (python-control) of e = S r with r = t.
Stf = control.tf([3, -12, 0, 0], [3, 9, 9, 3])  # S = s^2 (s-4) / (s+1)^3 with common factor 3
Sexpr = sp.cancel(four["S"])
num, den = sp.fraction(Sexpr)
Stf = control.tf([float(x) for x in sp.Poly(num, s).all_coeffs()],
                 [float(x) for x in sp.Poly(den, s).all_coeffs()])
t = np.linspace(0, 60, 60001)
_, e = control.forced_response(Stf, T=t, U=t)
c.check("simulation r = t: |e(60)| < 1e-8", abs(e[-1]) < 1e-8, f"e(60) = {e[-1]:.1e}")

# Robustness of the conclusion: closed-loop poles numerically
L = control.tf([21, 9, 3], [3, -12, 0, 0])
cl = control.feedback(L, 1)
c.check("closed-loop poles numerically at -1 (triple)", np.allclose(np.sort_complex(cl.poles()), -1, atol=1e-4))
c.finish()
