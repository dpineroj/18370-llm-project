"""Verify 1.63.medium: S = s/(s^2+s+1) applied to y = 5 sin .1t + 3 sin .17t + .5 cos .9t + .1 t.

Claims: |S| = 0.1005, 0.1724, 0.9784 at 0.1, 0.17, 0.9 rad/s; amplitudes 0.5025, 0.5173,
0.4892; ramp -> constant 0.1; RMS of the sinusoidal part 4.138 -> 0.6162.
"""

import pathlib
import sys

import control
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.63.medium")
S = lambda s: s / (s**2 + s + 1)  # noqa: E731
claims = {0.1: (5, 0.1005, 0.5025), 0.17: (3, 0.1724, 0.5173), 0.9: (0.5, 0.9784, 0.4892)}
for w, (amp, g, out) in claims.items():
    gv = abs(S(1j * w))
    c.check(f"|S(j{w})| = {g} and amplitude {amp} -> {out}",
            round(gv, 4) == g and round(amp * gv, 4) == out, f"{gv:.6f}, {amp*gv:.6f}")

S_poles = np.roots([1, 1, 1])
c.check("S stable (poles -1/2 +- j sqrt(3)/2)", np.all(S_poles.real < 0))

# Time-domain simulation and least-squares extraction (independent route).
t = np.arange(0, 3000, 0.01)
y = 5 * np.sin(0.1 * t) + 3 * np.sin(0.17 * t) + 0.5 * np.cos(0.9 * t) + 0.1 * t
_, ycl = control.forced_response(control.tf([1, 0], [1, 1, 1]), T=t, U=y)
m = t > 500
cols = [np.ones(m.sum()), t[m]]
for w in claims:
    cols += [np.sin(w * t[m]), np.cos(w * t[m])]
coef, *_ = np.linalg.lstsq(np.column_stack(cols), ycl[m], rcond=None)
amps = [np.hypot(coef[2 + 2 * i], coef[3 + 2 * i]) for i in range(3)]
c.check("simulation: constant 0.1, no residual ramp", abs(coef[0] - 0.1) < 1e-6 and abs(coef[1]) < 1e-9,
        f"const {coef[0]:.6f}, slope {coef[1]:.1e}")
c.check("simulation: amplitudes match frequency response",
        np.allclose(amps, [v[2] for v in claims.values()], atol=6e-5), str(np.round(amps, 5)))
rms_ol = np.sqrt((25 + 9 + 0.25) / 2)
rms_cl = np.sqrt(sum(a**2 for a in amps) / 2)
c.check("RMS of sinusoidal part 4.138 -> 0.6162 (ratio 0.1489)",
        round(rms_ol, 3) == 4.138 and round(rms_cl, 4) == 0.6162 and round(rms_cl / rms_ol, 4) == 0.1489,
        f"{rms_ol:.4f} -> {rms_cl:.4f}")
c.check("limiting case: S(0) = 0 (constant disturbances fully rejected), S(inf) = 0",
        S(1e-9) < 1e-8 and abs(S(1e9j)) < 1e-8)
c.finish()
