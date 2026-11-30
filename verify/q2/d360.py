"""Q2 d360: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d360")
a, b, c, d = sp.symbols("a b c d")
G = sp.Matrix([[a, b], [c, d]])
J = sp.Matrix([[0, 1], [1, 0]])
checks.check("Determinant under sensor interchange", (J * G).det() == -G.det() and J.inv() == J)
checks.finish()
