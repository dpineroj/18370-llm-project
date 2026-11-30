"""Q2 d343: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d343")
t = sp.symbols("t")
x, u = sp.Function("x")(t), sp.Function("u")(t)
a, b, c, d = sp.symbols("a b c d")
got = sp.diff(c * x + d * u, t).subs(x.diff(t), a * x + b * u)
checks.check(
    "Output derivative with sensor feedthrough",
    sp.expand(got) == a * c * x + b * c * u + d * u.diff(t),
)
checks.finish()
