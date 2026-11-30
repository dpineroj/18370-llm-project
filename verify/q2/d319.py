"""Q2 d319: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d319")
k, x, n = sp.symbols("k x n", positive=True)
U = k * (x / n) ** 2 / 2
checks.check("Compliant transmission reflection", -U.diff(x) == -k * x / n**2)
checks.finish()
