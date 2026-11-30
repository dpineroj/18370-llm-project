"""Q2 d379: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d379")
k = sp.symbols("k", positive=True)
roots = sp.solve(sp.Symbol("x") ** 2 + k, sp.Symbol("x"))
lim = [sp.limit(sp.Abs(z / k), k, 0, dir="+") for z in roots]
checks.check("Sensitivity of a repeated pole", lim == [sp.oo, sp.oo])
checks.finish()
