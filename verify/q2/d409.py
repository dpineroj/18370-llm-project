"""Q2 d409 (copied from Q3 d090): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d409")
s = sp.symbols("s")
F = 1 - 12 * s + sp.Order(s**2)
T = (F / (1 + F)).series(s, 0, 2).removeO()
c.check("Closed-loop first moment", -T.diff(s) / T.subs(s, 0) == 6)
c.finish()
