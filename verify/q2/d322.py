"""Q2 d322: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d322")
P, M, F = sp.symbols("P M F")
a = (P + F) / 2
b = (P - F) / 2
ends = [sp.solve(x - M, F)[0] for x in (b, a)]
checks.check("Cable-driven unilateral actuation", ends == [P - 2 * M, 2 * M - P])
checks.finish()
