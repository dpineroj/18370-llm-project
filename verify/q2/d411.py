"""Q2 d411 (copied from Q3 d092): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d411")
v = sp.symbols("v", real=True)
L = sp.I * (1 + (3 - 5 * sp.I) * v)
T = L / (1 + L)
slope = sp.im((T.diff(v) / T).subs(v, 0))
c.check("Group delay through a feedback loop", slope == -4)
c.finish()
