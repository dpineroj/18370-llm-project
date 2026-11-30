"""Q2 d328: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d328")
s, k = sp.symbols("s k", positive=True)
P = s / (s + 1)
C = k / s
U = sp.cancel(C / (1 + P * C) / s)
checks.check("Integral tracking feasibility", sp.limit(s**2 * U, s, 0) == k / (k + 1))
checks.finish()
