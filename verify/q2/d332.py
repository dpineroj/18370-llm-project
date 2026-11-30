"""Q2 d332: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d332")
a, w = sp.symbols("a w", positive=True)
H = (a - sp.I * w) / (a + sp.I * w)
slope = sp.simplify(sp.im(H.diff(w) / H))
checks.check(
    "Phase of a stable all-pass factor",
    sp.simplify(slope - sp.diff(-2 * sp.atan(w / a), w)) == 0 and H.subs(w, 0) == 1,
)
checks.finish()
