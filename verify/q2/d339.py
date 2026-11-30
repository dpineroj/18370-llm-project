"""Q2 d339: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d339")
a, t, K = sp.symbols("a t K", positive=True)
x = -a - t
required = sp.solve((x + a) ** 2 + sp.Symbol("gain"), sp.Symbol("gain"))[0]
checks.check("Root locus inverse gain feasibility", required.is_negative)
checks.finish()
