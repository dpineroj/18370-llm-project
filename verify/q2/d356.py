"""Q2 d356: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d356")
i, b, p, e, M, z = sp.symbols("i b p e M z")
rhs = i * e + b * (M - p * e - z)
checks.check(
    "Anti-windup tracking equilibrium",
    sp.simplify(sp.solve(rhs, z)[0] - (M - p * e + i * e / b)) == 0,
)
checks.finish()
