"""Independent bounded checks; mathematical universal claims also require proof review."""

import pathlib
import sys
import sympy as sp
import control as ct

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402
from _lib.loops import assert_internally_stable  # noqa: E402

c = Checks("1.6.hard")
s = sp.symbols("s")
# Independent cases exercise both alternatives and neither, omega=1.
cases = [
    ("plant zero", ct.tf([1, 0, 1], [1, 6, 12, 8]), ct.tf([1], [1]), True),
    ("controller pole", ct.tf([1], [1, 1]), ct.tf([1, 0], [1, 0, 1]), True),
    ("neither", ct.tf([1], [1, 1]), ct.tf([1], [1]), False),
]
for name, P, C, vanishes in cases:
    gang = assert_internally_stable(P, C)
    amplitude = abs(ct.evalfr(gang["PS"], 1j))
    c.check(
        name + ": independently stable and expected sinusoidal amplitude",
        (amplitude < 1e-9) == vanishes,
    )
# Algebraic valuation check: internal channels have numerators DpDc,NpDc,NcDp,NpNc.
# Coprime pairs imply at least one such numerator nonzero at each point.
valid = 0
covered = 0
for np0 in (0, 1):
    for dp0 in (0, 1):
        for nc0 in (0, 1):
            for dc0 in (0, 1):
                if (np0 or dp0) and (nc0 or dc0):
                    valid += 1
                    covered += bool(dp0 * dc0 or np0 * dc0 or nc0 * dp0 or np0 * nc0)
c.check(
    "coprimality prevents simultaneous cancellation in all four channels",
    covered == valid and valid == 9,
)
# Negative control: unstable internal cancellation invalidates naive reduced PS reasoning.
P = ct.tf([1, 0, 1], [1, 3, 3, 1])
C = ct.tf([1], [1, 0, 1])
rejected = False
try:
    assert_internally_stable(P, C)
except AssertionError:
    rejected = True
c.check("hidden imaginary cancellation is rejected", rejected)

c.finish()
