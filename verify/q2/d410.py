"""Q2 d410 (copied from Q3 d091): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d410")
s, K, z = sp.symbols("s K z")
p = s * (s + 10) + K * (s + z)
sols = sp.solve([p.subs(s, -8), p.diff(s).subs(s, -8)], (K, z))
c.check("Repeated root with a movable zero", sols == [(6, sp.Rational(32, 3))])
c.finish()
