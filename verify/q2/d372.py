"""Q2 d372: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d372")
M, h = sp.symbols("M h", positive=True)
maxjump = sp.integrate(M, (sp.Symbol("t"), -h, h))
checks.check("Tracking error across a velocity jump", sp.limit(maxjump, h, 0) == 0)
checks.finish()
