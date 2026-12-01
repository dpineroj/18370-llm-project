"""Q2 d413 (copied from Q3 d094): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d413")
s, k = sp.symbols("s k")
M = sp.Matrix([[2 * s**2 + s + 3 + k, -k], [2 * s - k, s**2 + k]])
num = M.adjugate()[0, 0]
det = M.det().subs({s: 5 * sp.I, k: 25})
c.check(
    "Active vibration absorber antiresonance",
    sp.solve(num.subs(s, 5 * sp.I), k) == [25] and det != 0,
)
c.finish()
