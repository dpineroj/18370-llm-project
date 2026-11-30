"""Q2 d321: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d321")
K, F, d = sp.symbols("K F d", positive=True)
lo = (-F - d) / K
hi = (F - d) / K
checks.check(
    "Static friction at a servo target",
    sp.simplify(K * lo + d) == -F and sp.simplify(K * hi + d) == F and K.is_positive,
)
checks.finish()
