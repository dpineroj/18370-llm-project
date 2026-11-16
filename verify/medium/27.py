"""Verify 1.27.medium: s^2+a1 s+a2 Hurwitz iff a1,a2>0; s^3+a1 s^2+a2 s+a3 Hurwitz iff a1,a2,a3>0 and a1 a2>a3."""

import pathlib
import sys
from fractions import Fraction

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.27.medium")
s = sp.symbols("s")


def crit2(a1, a2):
    return a1 > 0 and a2 > 0


def crit3(a1, a2, a3):
    return a1 > 0 and a2 > 0 and a3 > 0 and a1 * a2 > a3


def hurwitz_exact(coeffs):
    """Exact: count roots (sympy exact complex root counting) in the closed rectangle
    [0, R] x [-R, R] with Cauchy bound R; Hurwitz iff that count is zero (closed: includes jw axis)."""
    cs = [sp.Rational(x) for x in coeffs]
    p = sp.Poly(cs, s)
    R = 1 + max(abs(x) for x in cs[1:])
    return p.count_roots(0 - sp.I * R, R + sp.I * R) == 0


def hurwitz_argprinciple(coeffs):
    """Independent method: count RHP roots via the phase change of p(jw) (Mikhailov/Cauchy)."""
    a = np.array(coeffs, float)
    nd = len(a) - 1
    wmax = 1e4 * (1 + np.max(np.abs(a)))
    w = np.concatenate([np.linspace(0, 10, 50000), np.logspace(1, np.log10(wmax), 50000)[1:]])
    v = np.polyval(a, 1j * w)
    if np.min(np.abs(v)) < 1e-12:
        return False
    ph = np.unwrap(np.angle(v))
    # Hurwitz iff total phase change over [0, inf) is n*pi/2
    return abs((ph[-1] - ph[0]) - nd * np.pi / 2) < 0.3


# ---------------------------------------------------------------- exact identity of the proof
al, b, cc = sp.symbols("alpha b c", real=True)
lam = sp.expand((s + al) * (s ** 2 + b * s + cc))
A1, A2, A3 = [lam.coeff(s, k) for k in (2, 1, 0)]
c.check("expansion a1=alpha+b, a2=c+alpha b, a3=alpha c",
        sp.expand(A1 - (al + b)) == 0 and sp.expand(A2 - (cc + al * b)) == 0 and sp.expand(A3 - al * cc) == 0, "")
c.check("identity a1 a2 - a3 = b(c + alpha a1)", sp.expand(A1 * A2 - A3 - b * (cc + al * A1)) == 0, "")

# ---------------------------------------------------------------- boundary cases decided exactly
a1, a2 = sp.symbols("a1 a2", positive=True)
bd = sp.factor(s ** 3 + a1 * s ** 2 + a2 * s + a1 * a2)
c.check("a1 a2 = a3 boundary factors as (s+a1)(s^2+a2): roots on jw axis, not asymptotically stable",
        sp.expand(bd - (s + a1) * (s ** 2 + a2)) == 0, str(bd))
c.check("boundary instance (1,1,1) exact: roots -1, +-j", not hurwitz_exact([1, 1, 1, 1]) and
        set(sp.roots(s ** 3 + s ** 2 + s + 1, s)) == {-1, sp.I, -sp.I}, "")
c.check("a3=0 gives root at s=0 (not AS) though a1 a2 > a3", not hurwitz_exact([1, 2, 3, 0]) and crit3(2, 3, 0) is False,
        "")
c.check("quadratic a1=0: roots +-j sqrt(a2), not AS", not hurwitz_exact([1, 0, 4]) and not crit2(0, 4), "")
c.check("quadratic a2=0: root at 0, not AS", not hurwitz_exact([1, 3, 0]) and not crit2(3, 0), "")
c.check("cubic all positive but a1 a2 < a3 is unstable: s^3+s^2+s+2", not hurwitz_exact([1, 1, 1, 2]) and
        not crit3(1, 1, 2), "")
c.check("cubic (s+1)^3 Hurwitz and criterion holds", hurwitz_exact([1, 3, 3, 1]) and crit3(3, 3, 1), "")

# ---------------------------------------------------------------- exact random rational instances near the boundary
rng = np.random.default_rng(27)
mism3 = 0
n3 = 0
for _ in range(250):
    q1 = Fraction(int(rng.integers(-20, 60)), int(rng.integers(1, 10)))
    q2 = Fraction(int(rng.integers(-20, 60)), int(rng.integers(1, 10)))
    mode = rng.integers(0, 4)
    if mode == 0:  # straddle a1 a2 = a3
        eps = Fraction(int(rng.choice([-1, 1])), 10 ** int(rng.integers(1, 7)))
        q3 = q1 * q2 + eps
    elif mode == 1:  # exactly on the boundary
        q3 = q1 * q2
    elif mode == 2:  # a coefficient at zero
        q3 = Fraction(0) if rng.random() < 0.5 else Fraction(int(rng.integers(1, 30)))
        if rng.random() < 0.5:
            q1 = Fraction(0)
    else:
        q3 = Fraction(int(rng.integers(-30, 200)), int(rng.integers(1, 10)))
    n3 += 1
    if hurwitz_exact([1, q1, q2, q3]) != crit3(q1, q2, q3):
        mism3 += 1
c.check("cubic: exact RHP root counting agrees with criterion on 250 edge-biased rational instances", mism3 == 0,
        f"mismatches={mism3}/{n3}")

mism2 = 0
for _ in range(150):
    q1 = Fraction(int(rng.integers(-5, 6)), int(rng.integers(1, 5)))
    q2 = Fraction(int(rng.integers(-5, 6)), int(rng.integers(1, 5)))
    if hurwitz_exact([1, q1, q2]) != crit2(q1, q2):
        mism2 += 1
c.check("quadratic: exact RHP root counting agrees with criterion on 150 rational instances (incl. zeros)", mism2 == 0,
        f"mismatches={mism2}")

# ---------------------------------------------------------------- float random instances, two numerical methods
mm_roots, mm_arg = 0, 0
N = 3000
for _ in range(N):
    a = rng.normal(size=3) * 10 ** rng.uniform(-2, 2, size=3)
    if rng.random() < 0.6:
        a = np.abs(a)
        # bias toward a1 a2 ~ a3
        if rng.random() < 0.5:
            a[2] = a[0] * a[1] * (1 + rng.choice([-1, 1]) * 10 ** rng.uniform(-4, -1))
    roots = np.roots([1, *a])
    h_roots = bool(np.all(roots.real < 0))
    if h_roots != crit3(*a):
        mm_roots += 1
    if _ < 400 and hurwitz_argprinciple([1, *a]) != crit3(*a):
        mm_arg += 1
c.check("cubic: numpy roots agree with criterion on 3000 random (boundary-biased) instances", mm_roots == 0,
        f"mismatches={mm_roots}")
c.check("cubic: argument-principle phase test agrees with criterion on 400 instances", mm_arg == 0,
        f"mismatches={mm_arg}")

mm2 = 0
for _ in range(2000):
    a = rng.normal(size=2) * 10 ** rng.uniform(-2, 2, size=2)
    if np.all(np.roots([1, *a]).real < 0) != crit2(*a):
        mm2 += 1
c.check("quadratic: numpy roots agree with criterion on 2000 random instances", mm2 == 0, f"mismatches={mm2}")

# ---------------------------------------------------------------- necessity direction: random Hurwitz roots
bad = 0
for _ in range(2000):
    alpha = 10 ** rng.uniform(-3, 3)
    sig = 10 ** rng.uniform(-3, 3)
    om = 10 ** rng.uniform(-3, 3)
    if rng.random() < 0.5:
        quad = [1, 2 * sig, sig ** 2 + om ** 2]
    else:
        r1, r2 = 10 ** rng.uniform(-3, 3, size=2)
        quad = [1, r1 + r2, r1 * r2]
    coeffs = np.polymul([1, alpha], quad)
    if not crit3(*coeffs[1:]):
        bad += 1
c.check("necessity: polynomials built from LHP roots always satisfy criterion (2000 cases)", bad == 0, f"bad={bad}")

# sufficiency argument step: real root of cubic with positive coeffs is negative
neg = 0
for _ in range(500):
    a = 10 ** rng.uniform(-3, 3, size=3)
    rr = [r.real for r in np.roots([1, *a]) if abs(r.imag) < 1e-9 * (1 + abs(r))]
    if not all(x < 0 for x in rr):
        neg += 1
c.check("all real roots negative when coefficients positive (proof step)", neg == 0, f"bad={neg}")

# ---------------------------------------------------------------- scaling (units) sanity: s -> k s
k = sp.symbols("k", positive=True)
a1s, a2s, a3s = sp.symbols("a1 a2 a3", positive=True)
expr = a1s * a2s - a3s
scaled = (k * a1s) * (k ** 2 * a2s) - k ** 3 * a3s
c.check("criterion is time-scale invariant (a_i -> k^i a_i scales a1a2-a3 by k^3)",
        sp.simplify(scaled - k ** 3 * expr) == 0, "")

c.finish()
