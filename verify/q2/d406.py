"""Q2 d406 (copied from Q3 d087): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d406")
s = sp.symbols("s")
W = (s + 1) / (s * (s + 27) * (s - 1))
residue = sp.limit((s - 1) * W, s, 1)
c.check("Hidden mode in a DC servo", residue == sp.Rational(1, 14))
c.finish()
