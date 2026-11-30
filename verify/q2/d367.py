"""Q2 d367: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d367")
a = sp.symbols("a")
A = sp.Matrix([[a, 1], [0, 1]])
C = sp.Matrix([[1, 0]])
O = C.col_join(C * A)
checks.check("Sampled actuator bias offset", O.det() == 1 and O.inv()[1, :] == sp.Matrix([[-a, 1]]))
checks.finish()
