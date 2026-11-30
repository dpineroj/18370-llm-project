"""Q2 d302: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d302")
s, k = sp.symbols("s k")
t = sp.symbols("t", positive=True)
P = sp.Poly(s * (s + 3) - t * (s + 1), s)
discriminant = sp.discriminant(P, s)
checks.check(
    "Negative-gain branch ordering", P.TC().is_negative and sp.simplify(discriminant - (3 - t)**2) == 4*t and (4*t).is_positive
)
checks.finish()
