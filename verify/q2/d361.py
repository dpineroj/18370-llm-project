"""Q2 d361: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d361")
k, a, b, c = sp.symbols("k a b c")
r = a + b * k + c * k**2
diff = lambda f: sp.expand(f.subs(k, k + 1) - f)
second = diff(diff(r))
checks.check("Polynomial reference annihilation", second == 2 * c and diff(second) == 0)
checks.finish()
