"""Verify 1.50.medium: L = k a1 a2 / (s (s+a1)(s+a2)).

Claims: stable iff 0 < k < a1 + a2; boundary k = a1 + a2; oscillation at w = sqrt(a1 a2);
upper gain margin for nominal k0: (a1 + a2)/k0.
"""

import pathlib
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.50.medium")
rng = np.random.default_rng(50)


def maxre(k, a1, a2):
    return np.roots([1, a1 + a2, a1 * a2, k * a1 * a2]).real.max()


worst_k, worst_w, interval_ok = 0.0, 0.0, True
for _ in range(200):
    a1, a2 = 10 ** rng.uniform(-2, 3, 2)
    kc = brentq(lambda k: maxre(k, a1, a2), 1e-9, 10 * (a1 + a2) + 1, xtol=1e-14, rtol=1e-14)
    worst_k = max(worst_k, abs(kc - (a1 + a2)) / (a1 + a2))
    r = np.roots([1, a1 + a2, a1 * a2, kc * a1 * a2])
    worst_w = max(worst_w, abs(abs(r[np.argmax(r.real)].imag) - np.sqrt(a1 * a2)) / np.sqrt(a1 * a2))
    ks = (a1 + a2) * np.r_[np.logspace(-6, -1e-6, 50), 1 + np.logspace(-6, 1, 50)]
    st = np.array([maxre(k, a1, a2) < 0 for k in ks])
    interval_ok &= st[:50].all() and not st[50:].any()
c.check("200 random (a1, a2): stable set is exactly 0 < k < a1 + a2", interval_ok)
c.check("boundary gain = a1 + a2 (root finding on closed-loop poles)", worst_k < 1e-7, f"rel {worst_k:.1e}")
c.check("oscillation frequency = sqrt(a1 a2)", worst_w < 1e-5, f"rel {worst_w:.1e}")

# Nyquist route: phase crossover and gain margin for nominal k0.
for a1, a2, k0 in [(1, 10, 2), (3, 7, 9.5), (0.2, 50, 1)]:
    w = np.logspace(-4, 4, 400001)
    L = k0 * a1 * a2 / (1j * w * (1j * w + a1) * (1j * w + a2))
    ph = np.unwrap(np.angle(L))
    i = np.argmin(abs(ph + np.pi))
    c.check(f"(a1,a2,k0)=({a1},{a2},{k0}): GM {1/abs(L[i]):.5f} = (a1+a2)/k0 = {(a1+a2)/k0:.5f}",
            abs(1 / abs(L[i]) - (a1 + a2) / k0) / ((a1 + a2) / k0) < 1e-4)
c.check("k = 0 endpoint excluded (closed-loop pole at s = 0)", abs(maxre(0.0, 1, 10)) < 1e-12)
c.finish()
