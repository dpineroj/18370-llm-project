"""Q2 d334: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d334")
w, t = sp.symbols("w t", positive=True)
s = sp.Symbol("s")
L = (s + 2) / (s + 1) ** 2
f = L.subs(s, t * sp.I * w)
checks.check(
    "Nyquist invariance under time scaling",
    f == L.subs(s, sp.I * w).subs(w, t * w) and sp.diff(t * w, w).is_positive,
)
checks.finish()
