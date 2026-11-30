"""Q2 d364: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d364")
c, a, b = sp.symbols("c a b", positive=True)
p = -a + sp.I * b
z = lambda r: -sp.re(r) / sp.Abs(r)
checks.check("Damping ratio under modal time rescaling", sp.simplify(z(c * p) - z(p)) == 0)
checks.finish()
