"""Q2 d415 (copied from Q3 d096): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d415")
h, u = sp.symbols("h u")
f = u**2 - h
a = f.diff(h) - 2 * f.diff(u)
m = sp.exp(a.subs(u, 6)) * sp.exp(a.subs(u, -6))
c.check("Tank servo periodic linearization", sp.simplify(m - sp.exp(-2)) == 0)
c.finish()
