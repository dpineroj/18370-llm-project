"""Verify 1.2.medium: Bode phase is determined by the magnitude for stable minimum-phase G.

Claim: True (with the standard positive-gain convention; -G has the same magnitude and
phase shifted by 180 deg). Checks: (1) reconstruct phase from |G| via the Bode gain-phase
integral for random stable minimum-phase G incl. edge cases; (2) the same reconstruction
fails for non-minimum-phase G (so the hypothesis is used); (3) random search finds no second
stable, min-phase, positive-gain G with the same magnitude.
"""

import pathlib
import sys

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.2.medium")
rng = np.random.default_rng(42)


def G(s, zeros, poles, k=1.0):
    return k * np.prod([s - z for z in zeros], axis=0) / np.prod([s - p for p in poles], axis=0)


def bode_phase(zeros, poles, w0, k=1.0):
    """phi(w0) = (1/pi) int dlog|G|/du * log coth(|u|/2) du, u = ln(w/w0)."""
    def dlogmag(u):
        w = w0 * np.exp(u)
        h = 1e-6
        a = np.log(abs(G(1j * w * np.exp(h), zeros, poles, k)))
        b = np.log(abs(G(1j * w * np.exp(-h), zeros, poles, k)))
        return (a - b) / (2 * h)

    f = lambda u: dlogmag(u) * np.log(1 / np.tanh(abs(u) / 2))  # noqa: E731
    total = 0.0
    for lo, hi in [(-60, -1e-9), (1e-9, 60)]:
        v, _ = quad(f, lo, hi, limit=400, points=None)
        total += v
    return total / np.pi


def rand_system(n_poles, n_zeros, min_phase=True):
    poles, zeros = [], []
    while len(poles) < n_poles:
        if rng.random() < 0.4 and n_poles - len(poles) >= 2:
            a, b = rng.uniform(0.05, 3), rng.uniform(0.1, 5)
            poles += [complex(-a, b), complex(-a, -b)]
        else:
            poles.append(complex(-rng.uniform(0.02, 10)))
    if rng.random() < 0.3:  # repeated-pole edge case: repeat a real pole or a whole conjugate pair
        p = poles[0]
        poles += [p] if p.imag == 0 else [p, np.conj(p)]
    assert all(any(abs(np.conj(p) - q) < 1e-12 for q in poles) for p in poles), "G must be real-rational"
    for _ in range(n_zeros):
        zr = rng.uniform(0.05, 10)
        zeros.append(complex(-zr if min_phase else zr))
    return zeros, poles


max_err = 0.0
for _ in range(25):
    zeros, poles = rand_system(rng.integers(1, 4), rng.integers(0, 2))
    for w0 in (0.1, 1.0, 5.0):
        true = np.angle(G(1j * w0, zeros, poles))
        est = bode_phase(zeros, poles, w0)
        diff = (est - true + np.pi) % (2 * np.pi) - np.pi
        max_err = max(max_err, abs(np.degrees(diff)))
c.check("phase reconstructed from |G| for 25 random stable min-phase G (75 freqs)",
        max_err < 0.05, f"max error {max_err:.2e} deg")

nmp_fail = 0
for _ in range(10):
    zeros, poles = rand_system(2, 1, min_phase=False)
    true = np.angle(G(1j * 1.0, zeros, poles))
    est = bode_phase(zeros, poles, 1.0)
    nmp_fail += abs(np.degrees((est - true + np.pi) % (2 * np.pi) - np.pi)) > 1.0
c.check("hypothesis used: reconstruction fails for RHP-zero systems", nmp_fail == 10, f"{nmp_fail}/10")

# |G(jw)|^2 = G(s)G(-s) fixes roots up to mirroring; stable + min-phase picks the LHP ones.
# Search: mirror subsets of zeros/poles of random systems; any alternative with all poles in
# the open LHP and no RHP zeros and the same |G| must be identical.
alts = 0
for _ in range(300):
    zeros, poles = rand_system(rng.integers(1, 4), rng.integers(0, 3))
    w = np.logspace(-2, 2, 50)
    base = abs(G(1j * w, zeros, poles))
    for mask in range(1, 2 ** (len(zeros) + len(poles))):
        z2 = [(-np.conj(z) if mask >> i & 1 else z) for i, z in enumerate(zeros)]
        p2 = [(-np.conj(p) if mask >> (len(zeros) + i) & 1 else p) for i, p in enumerate(poles)]
        if all(p.real < 0 for p in p2) and all(z.real <= 0 for z in z2):
            if np.allclose(abs(G(1j * w, z2, p2)), base) and not np.allclose(
                    G(1j * w, z2, p2), G(1j * w, zeros, poles)):
                alts += 1
c.check("no distinct stable min-phase positive-gain G with the same magnitude (300 systems)", alts == 0)

# Caveat documented: -G has the same magnitude, phase differs by exactly 180 deg.
w = np.logspace(-2, 2, 20)
zeros, poles = rand_system(2, 1)
d = np.angle(G(1j * w, zeros, poles, -1.0) / G(1j * w, zeros, poles, 1.0), deg=True)
c.check("caveat: sign of gain shifts phase by exactly 180 deg", np.allclose(abs(d), 180))
c.finish()
