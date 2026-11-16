"""Verify 1.8.medium: P = 1/((s+1)(s+alpha)), C = 1/s, unity negative feedback.

Claims: internally stable iff alpha > (sqrt(5)-1)/2 (open); with kC, stable iff
0 < k < alpha(1+alpha), so upper GM = alpha(1+alpha) = alpha^2 + alpha, lower GM = 0
(no lower limit; stable for all 0 < k <= 1).
"""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.8.medium")
A0 = (np.sqrt(5) - 1) / 2


def stable(alpha, k=1.0):
    # chi = s(s+1)(s+alpha) + k; P and C have no zeros, so no cancellations are possible
    return np.max(np.roots([1, 1 + alpha, alpha, k]).real) < 0


alphas = np.linspace(-5, 50, 55001)
st = np.array([stable(a) for a in alphas])
first = alphas[np.argmax(st)]
c.check("alpha sweep (-5..50, step 1e-3): stable set is one interval starting near 0.618",
        st[alphas > A0 + 1e-3].all() and not st[alphas < A0 - 1e-3].any(), f"first stable {first:.3f}")
s_, a_ = sp.symbols("s a")
a_end = (sp.sqrt(5) - 1) / 2
chi_end = sp.expand((s_**3 + (1 + a_) * s_**2 + a_ * s_ + 1).subs(a_, a_end))
# Exact identity: chi = (s^2 + a)(s + 1 + a) at the endpoint (a^2 + a = 1), so roots +-j sqrt(a).
ident = sp.simplify(sp.expand((s_**2 + a_end) * (s_ + 1 + a_end)) - chi_end)
c.check("exact: at alpha = (sqrt5-1)/2, chi = (s^2 + alpha)(s + 1 + alpha), roots +-j sqrt(alpha) "
        "on the imaginary axis, so the endpoint is excluded (claim: open interval)",
        ident == 0 and sp.simplify(a_end) > 0, f"residual {ident}")

rng = np.random.default_rng(5)
worst = 0.0
for a in np.r_[rng.uniform(A0 + 1e-3, 30, 30), [0.62, 1.0, 100.0]]:
    ks = np.logspace(-6, np.log10(a * (1 + a)) + 1, 4001)
    s = np.array([stable(a, k) for k in ks])
    kmax = ks[np.argmin(s)] if not s.all() else np.inf
    lo, hi = ks[np.argmin(s) - 1], ks[np.argmin(s)]
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if stable(a, mid) else (lo, mid)
    worst = max(worst, abs(lo - a * (1 + a)) / (a * (1 + a)))
    c_ok = s[: np.argmin(s)].all() and not s[np.argmin(s):].any()
    if not c_ok:
        c.check(f"alpha={a:.3f}: stable k-set is a single interval from 0", False)
c.check("k sweep: stable for all k in (0, alpha(1+alpha)) for 33 alphas", worst < 1e-9, f"rel {worst:.1e}")

# Independent frequency-domain check: phase crossover at w = sqrt(alpha), |L| = 1/(alpha(1+alpha)).
for a in (0.8, 2.0, 7.0):
    w = np.logspace(-3, 3, 200001)
    L = 1 / (1j * w * (1j * w + 1) * (1j * w + a))
    ph = np.unwrap(np.angle(L))
    i = np.argmin(abs(ph + np.pi))
    c.check(f"alpha={a}: Nyquist GM = {1/abs(L[i]):.5f} vs alpha(1+alpha) = {a*(1+a):.5f}",
            abs(1 / abs(L[i]) - a * (1 + a)) / (a * (1 + a)) < 1e-4)
c.check("lower GM: stable at k = 1e-6 for alpha = 0.7, 3, 30", all(stable(a, 1e-6) for a in (0.7, 3, 30)))
c.check("special alpha = 0, 1: alpha=0 unstable (no cancellation), alpha=1 stable",
        not stable(0.0) and stable(1.0))
c.finish()
