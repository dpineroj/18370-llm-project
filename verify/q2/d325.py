"""Q2 d325: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d325")
s, z, a = sp.symbols("s z a", positive=True)
u, v = sp.symbols("u v", nonzero=True)
P = (s - z) / (s + a) ** 2
Y = sp.cancel(P * u / (v + P * u) / s)
checks.check(
    "Reference shaping at a plant zero",
    sp.simplify(Y.subs(s, z)) == 0 and sp.exp(-z * s).is_positive,
)
checks.finish()
