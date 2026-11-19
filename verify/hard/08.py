"""Independent bounded checks; mathematical universal claims also require proof review."""

import pathlib
import sys
import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.8.hard")
s = sp.symbols("s")
# For a real Hurwitz polynomial, constant and leading coefficient have same sign.
# Properness makes deg(sD)=deg(D)+1 > deg(N), hence common leading coefficient.
rng = np.random.default_rng(8)
checks = []
for degree in range(1, 7):
    for _ in range(30):
        roots = -rng.uniform(0.1, 5, degree)
        coeff = np.poly(roots)
        checks.append(coeff[0] * coeff[-1] > 0)
c.check("Hurwitz examples have equal endpoint coefficient signs", all(checks))
for order in range(0, 5):
    D = sum(sp.Integer(j + 1) * s**j for j in range(order + 1))
    N = sum(sp.Integer(2 * j + 1) * s**j for j in range(order + 1))
    plus = sp.Poly(s * D + N, s)
    minus = sp.Poly(s * D - N, s)
    c.check(
        f"proper order {order}: same leading, opposite constants",
        plus.LC() == minus.LC() and plus.TC() == -minus.TC() and plus.TC() != 0,
    )
zero_constant_example = (s * (s + 1) + s).subs(s, 0)
c.check("zero numerator constant gives forbidden origin root", zero_constant_example == 0)
# Static positive gain stabilizes k=+1 and destabilizes k=-1.
positive_sign_root = np.roots([1, 2])[0]
negative_sign_root = np.roots([1, -2])[0]
c.check(
    "negative control: stabilizing one sign is insufficient",
    positive_sign_root < 0 and negative_sign_root > 0,
)

c.finish()
