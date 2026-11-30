"""Q2 d377: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d377")
w = sp.symbols("w", real=True)
s = sp.Symbol("s")
L = (s + 2) / (s + 1) ** 3
H = L.subs(s, sp.I * w)
checks.check(
    "Phase of a conjugate-symmetric loop",
    sp.simplify(H.subs(w, -w) - sp.conjugate(H)) == 0 and H.subs(w, 0) > 0,
)
checks.finish()
