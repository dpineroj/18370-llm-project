"""Verify 1.52.medium: P=k e^{-sqrt s}: phase -180 deg first at w=2 pi^2, gain k e^{-pi} there, critical k=e^pi."""

import pathlib
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.optimize import brentq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.52.medium")
mp.mp.dps = 30

W180 = 2 * np.pi**2


def P(w, k=1.0):
    # principal-branch complex sqrt of j*w (numpy default), independent of the closed form
    return k * np.exp(-np.sqrt(1j * np.asarray(w, dtype=complex)))


# ---- 1. dense grid: unwrapped phase, first -180 crossing found numerically ----
w = np.logspace(-4, 4, 400_001)
ph = np.unwrap(np.angle(P(w)))
idx = np.argmax(ph <= -np.pi)
c.check("grid: phase reaches -pi somewhere in [1e-4,1e4]", ph[-1] < -np.pi, f"final phase {ph[-1]:.2f}")
w_lo, w_hi = w[idx - 1], w[idx]
# refine with brentq on the unwrapped phase via local continuation (phase is continuous; use angle of P*e^{j pi})
f = lambda x: np.angle(P(x) * np.exp(1j * np.pi))  # zero where arg P = -pi (mod 2pi) near bracket
w180_num = brentq(f, w_lo, w_hi, xtol=1e-14)
c.check("first -180 deg crossing at 2 pi^2 (grid+brentq)", abs(w180_num - W180) < 1e-8,
        f"numeric {w180_num:.12f} vs 2pi^2 {W180:.12f}")
c.check("no -180 crossing below 2 pi^2 (phase > -pi on grid for w < 2pi^2*(1-1e-6))",
        np.all(ph[w < W180 * (1 - 1e-6)] > -np.pi), "")

# mpmath findroot on arg/imag condition with explicit starting point
g = lambda x: mp.im(mp.exp(-mp.sqrt(mp.mpc(0, x))))
r = mp.findroot(g, mp.mpf(18), maxsteps=50)
c.check("mpmath findroot Im P=0 from start 18 converges to 2pi^2 with Re P<0",
        abs(r - 2 * mp.pi**2) < 1e-20 and mp.re(mp.exp(-mp.sqrt(mp.mpc(0, r)))) < 0, f"root {r}")

# ---- 2. gain at w180 ----
k_test = 3.7
g180 = abs(P(w180_num, k_test))
c.check("|P(j w180)| = k e^{-pi}", abs(g180 - k_test * np.exp(-np.pi)) < 1e-12,
        f"{g180:.15f} vs {k_test*np.exp(-np.pi):.15f}; ratio/k={g180/k_test:.5f}")

# exact symbolic: sqrt(j 2pi^2) = pi(1+j), so P = -k e^{-pi}
ks = sp.symbols("k", positive=True)
Pex = ks * sp.exp(-sp.sqrt(sp.I * 2 * sp.pi**2))
c.check("sympy exact: P(j 2pi^2) + k e^{-pi} == 0", sp.simplify(sp.expand_complex(Pex + ks * sp.exp(-sp.pi))) == 0,
        str(sp.simplify(sp.expand_complex(Pex))))
c.check("sympy exact: e^{-pi}*e^{pi} == 1 (k=e^pi puts point at -1)",
        sp.simplify(sp.expand_complex(Pex.subs(ks, sp.exp(sp.pi)) + 1)) == 0, "")

# ---- 3. other listed axis crossings ----
claims = [
    (np.pi**2 / 2, -1j * np.exp(-np.pi / 2)),
    (9 * np.pi**2 / 2, 1j * np.exp(-3 * np.pi / 2)),
    (18 * np.pi**2, -np.exp(-3 * np.pi)),
    (8 * np.pi**2, np.exp(-2 * np.pi)),
    (32 * np.pi**2, np.exp(-4 * np.pi)),
]
ok = all(abs(P(wc) - pc) < 1e-12 * max(1, abs(pc)) * 1e3 for wc, pc in claims)
c.check("listed axis crossings (-j e^{-pi/2}, +j e^{-3pi/2}, -e^{-3pi}, e^{-2pi}, e^{-4pi})", ok,
        "; ".join(f"w={wc:.3f}:{P(wc):.3e}" for wc, _ in claims))
# negative real-axis crossings from grid: sign changes of Im with Re<0
Pg = P(w)
sc = np.where((np.sign(Pg.imag[:-1]) != np.sign(Pg.imag[1:])) & (Pg.real[:-1] < 0))[0]
wneg = np.array([brentq(lambda x: P(x).imag, w[i], w[i + 1]) for i in sc])
expect = np.array([2 * (2 * n - 1) ** 2 * np.pi**2 for n in range(1, len(wneg) + 1)])
c.check("all negative-real crossings on grid match 2(2n-1)^2 pi^2", len(wneg) >= 3 and np.allclose(wneg, expect, rtol=1e-9),
        f"found {np.round(wneg[:4],4)} expected {np.round(expect[:4],4)}")
c.check("leftmost negative-real crossing is the first one (-e^{-pi})",
        np.argmin(P(wneg).real) == 0, f"crossing values {P(wneg[:3]).real}")

# ---- 4. spiral shape: radius shrink e^{-2pi} per turn, monotone magnitude ----
c.check("radius shrinks by e^{-2pi} per full turn", abs(abs(P(8 * np.pi**2)) - np.exp(-2 * np.pi)) < 1e-14, "")
c.check("|P| strictly decreasing, phase strictly decreasing (clockwise) on grid",
        np.all(np.diff(np.abs(Pg)) < 0) and np.all(np.diff(ph) < 0), "")
c.check("mirror symmetry P(-jw) = conj P(jw)", np.allclose(P(-w[::997]), np.conj(P(w[::997]))), "")

# ---- 5. limiting cases ----
c.check("limit w->0: P -> k", abs(P(1e-14, 2.0) - 2.0) < 1e-6, f"{P(1e-14,2.0)}")
c.check("limit w->inf: P -> 0", abs(P(1e8)) < 1e-100 or abs(P(1e8)) < 1e-50, f"{abs(P(1e8)):.2e}")

# ---- 6. closed-loop stability via Nyquist winding number (independent of the crossing formula) ----
def winding(k):
    ww = np.concatenate([-np.logspace(5, -6, 300_000), np.logspace(-6, 5, 300_000)])
    F = 1 + P(ww, k)
    return (np.unwrap(np.angle(F))[-1] - np.unwrap(np.angle(F))[0]) / (2 * np.pi)

kc = np.exp(np.pi)
wn = {kk: round(winding(kk), 3) for kk in [0.5 * kc, 0.99 * kc, 1.01 * kc, 2 * kc, kc * np.exp(2 * np.pi) * 1.01]}
c.check("winding of 1+P about 0: zero for k<e^pi, nonzero for k>e^pi",
        abs(wn[0.5 * kc]) < 1e-3 and abs(wn[0.99 * kc]) < 1e-3 and abs(wn[1.01 * kc]) > 0.5 and abs(wn[2 * kc]) > 0.5,
        str({f"{kk/kc:.3g}e^pi": v for kk, v in wn.items()}))
# boundary sweep: locate the transition gain by bisection on winding number
lo, hi = 0.5 * kc, 2 * kc
for _ in range(25):
    mid = 0.5 * (lo + hi)
    if abs(winding(mid)) < 0.5:
        lo = mid
    else:
        hi = mid
c.check("bisected stability boundary gain equals e^pi", abs(0.5 * (lo + hi) - kc) < 1e-4 * kc,
        f"boundary {0.5*(lo+hi):.6f} vs e^pi {kc:.6f}")

# ---- 7. closed-loop roots of 1 + k e^{-sqrt s} = 0 via mpmath findroot from explicit starts ----
def cl_roots(k, starts):
    mp.mp.dps = 20
    out = []
    # bounded Newton iteration (mpmath, explicit derivative); abort if iterate leaves |s|<1e4
    for s0 in starts:
        r = mp.mpc(*s0)
        ok = False
        for _ in range(60):
            if abs(r) > 1e4 or abs(r) < 1e-12:
                break
            e = mp.exp(-mp.sqrt(r))
            fval = 1 + k * e
            dval = -k * e / (2 * mp.sqrt(r))
            step = fval / dval
            r = r - step
            if abs(step) < 1e-15 * max(1, abs(r)):
                ok = True
                break
        if not ok:
            continue
        # polish/confirm with mpmath findroot from the Newton result
        try:
            r = mp.findroot(lambda s: 1 + k * mp.exp(-mp.sqrt(s)), r, tol=1e-18, maxsteps=10)
        except Exception:
            continue
        if abs(1 + k * mp.exp(-mp.sqrt(r))) < 1e-12 and abs(mp.im(r)) > 0 and not (mp.re(r) < 0 and abs(mp.im(r)) < 1e-12):
            out.append(complex(r))
    return out

rng = np.random.default_rng(52)
starts = [(1.0, 20.0), (1.0, -20.0), (5.0, 25.0), (0.1, 19.0)] + [tuple(v) for v in
          np.column_stack([rng.uniform(0.01, 30, 40), rng.uniform(-60, 60, 40)])]
r_hi = cl_roots(mp.mpf(1.05) * mp.e**mp.pi, starts)
r_lo = cl_roots(mp.mpf(0.95) * mp.e**mp.pi, starts)
r_at = cl_roots(mp.e**mp.pi, [(0.0, 19.0), (0.01, 20.0)])
c.check("k=1.05 e^pi: closed loop has a RHP root", any(z.real > 0 for z in r_hi),
        f"{[f'{z:.4f}' for z in r_hi[:3]]}")
c.check("k=0.95 e^pi: roots found and all are LHP from 44 RHP starts", bool(r_lo) and all(z.real < 0 for z in r_lo),
        f"{len(r_lo)} roots, max Re {max([z.real for z in r_lo], default=float('nan')):.4f}")
c.check("k=e^pi: closed-loop root at s=j 2pi^2 on the imaginary axis",
        any(abs(z - 1j * W180) < 1e-8 for z in r_at), f"{r_at}")

# ---- 8. units / numbers sanity ----
c.check("numerics: 2pi^2=19.74, e^{-pi}=0.0432, e^pi=23.14",
        abs(W180 - 19.74) < 0.005 and abs(np.exp(-np.pi) - 0.0432) < 5e-5 and abs(kc - 23.14) < 0.005,
        f"{W180:.4f}, {np.exp(-np.pi):.5f}, {kc:.4f}")

c.finish()
