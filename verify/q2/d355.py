"""Q2 d355: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d355")
q, e, T, z = sp.symbols("q e T z")
phi = q * (z + e * T)
sol = sp.solve(phi - z, z)[0]
checks.check("Reset controller periodic state", sp.simplify(sol - q * e * T / (1 - q)) == 0)
checks.finish()
