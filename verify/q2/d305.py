"""Q2 d305: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d305")
s, z, c = sp.symbols("s z c", nonzero=True)
D = sp.Function("D")
N = c * (s - z)
k = -D(s) / N
lim = sp.simplify(k * (s - z)).subs(s, z)
checks.check("Root-locus finite-zero convergence", sp.simplify(lim + D(z) / sp.diff(N, s)) == 0)
checks.finish()
