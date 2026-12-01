"""Q2 d419 (copied from Q3 d100): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d419")
z = sp.symbols("z")
den = z * z + z / 2 + 1
roots = sp.solve(den, z)
moduli = [sp.simplify(r * sp.conjugate(r)) for r in roots]
c.check(
    "Feedback impulse summability at the unit circle", moduli == [1, 1] and den.subs(z, -1) != 0
)
c.finish()
