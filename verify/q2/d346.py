"""Q2 d346: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d346")
T = sp.symbols("T", positive=True)
M = sp.Matrix([[1, 1, 1], [0, -T, -2 * T], [0, T**2, 4 * T**2]])
w = M.inv() * sp.Matrix([0, 1, 0])
checks.check("Kinematic velocity from a sampled encoder", w == sp.Matrix([3, -4, 1]) / (2 * T))
checks.finish()
