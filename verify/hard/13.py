"""Verify 1.13.hard: for P=1/s, C=Q/(1-PQ) is internally stabilizing iff Q in RH_inf, Q(0)=0, Q'(0)=1."""

import pathlib
import sys
from fractions import Fraction

import numpy as np
import sympy as sp
from scipy import signal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.13.hard")
s = sp.symbols("s")
rng = np.random.default_rng(1313)


# ---------------------------------------------------------------- exact helpers
def to_frac(x):
    x = sp.Rational(x)
    return Fraction(int(x.p), int(x.q))


def routh_hurwitz(poly):
    """Exact Routh test: True iff all roots of poly lie in the open LHP."""
    co = [to_frac(v) for v in sp.Poly(poly, s).all_coeffs()]
    while co and co[0] == 0:
        co.pop(0)
    if not co:
        return False
    if co[0] < 0:
        co = [-v for v in co]
    n = len(co) - 1
    if n == 0:
        return co[0] != 0
    width = n // 2 + 1
    r0 = co[0::2] + [Fraction(0)] * (width - len(co[0::2]))
    r1 = co[1::2] + [Fraction(0)] * (width - len(co[1::2]))
    col = [r0[0], r1[0]]
    a, b = r0, r1
    for _ in range(2, n + 1):
        if b[0] == 0:
            return False
        new = [(b[0] * a[i + 1] - a[0] * b[i + 1]) / b[0] for i in range(width - 1)] + [Fraction(0)]
        a, b = b, new
        col.append(new[0])
    return all(v > 0 for v in col)


def reduced(num, den):
    num = sp.Poly(num, s, domain="QQ")
    den = sp.Poly(den, s, domain="QQ")
    g = sp.gcd(num, den)
    return sp.quo(num, g), sp.quo(den, g)


def in_RHinf(num, den):
    """num/den proper with all poles in open LHP (after exact cancellation)."""
    n, d = reduced(num, den)
    if n.is_zero:
        return True
    return n.degree() <= d.degree() and routh_hurwitz(d.as_expr())


def controller(nq, dq):
    """C = Q/(1 - Q/s) = s*nq/(s*dq - nq), reduced."""
    return reduced(s * nq, s * dq - nq)


def stable_by_definition(nq, dq):
    """All four maps S, PS, CS, T in RH_inf, computed from P=1/s and reduced C."""
    nc, dc = controller(nq, dq)
    nc, dc = nc.as_expr(), dc.as_expr()
    ch = sp.expand(s * dc + nc)  # common denominator of the Gang of Four for P=1/s
    maps = {"S": s * dc, "PS": dc, "CS": s * nc, "T": nc}
    return all(in_RHinf(m, ch) for m in maps.values()), (nc, dc)


def stable_by_charpoly(nq, dq):
    """Coprime-factor test: C proper and s*dc + nc Hurwitz."""
    nc, dc = controller(nq, dq)
    if nc.degree() > dc.degree():
        return False
    return routh_hurwitz(sp.expand(s * dc.as_expr() + nc.as_expr()))


def youla_param_stable(nq, dq):
    """Youla with N=1/(s+1), M=s/(s+1), X=Y=1: Q = M(X+M Q1) -> Q1 = (Q(s+1)-s)(s+1)/s^2."""
    return in_RHinf(sp.expand((nq * (s + 1) - s * dq) * (s + 1)), sp.expand(s**2 * dq))


# ---------------------------------------------------------------- 0. sanity of the Routh test
bad = 0
for _ in range(300):
    deg = int(rng.integers(1, 7))
    co = [int(v) for v in rng.integers(-3, 10, size=deg + 1)]
    if co[0] == 0:
        co[0] = 1
    p = sum(sp.Integer(v) * s ** (deg - i) for i, v in enumerate(co))
    r = np.roots(co)
    if np.min(np.abs(r.real)) < 1e-6:  # skip numerically ambiguous cases
        continue
    if routh_hurwitz(p) != bool(np.all(r.real < 0)):
        bad += 1
c.check("exact Routh test agrees with numpy root locations on random polynomials", bad == 0, f"mismatches={bad}")
c.check("Routh test rejects imaginary-axis roots exactly", (not routh_hurwitz(s**3 + s**2 + s + 1)) and (not routh_hurwitz(s * (s + 1))),
        "s^3+s^2+s+1=(s+1)(s^2+1), s(s+1)")

# ---------------------------------------------------------------- 1. symbolic closed-loop maps from the definition
q = sp.symbols("q")
P = 1 / s
C = q / (1 - P * q)
S_ = sp.simplify(1 / (1 + P * C))
T_ = sp.simplify(P * C / (1 + P * C))
PS_ = sp.simplify(P / (1 + P * C))
CS_ = sp.simplify(C / (1 + P * C))
ok_maps = all(sp.simplify(a - b) == 0 for a, b in [(CS_, q), (T_, q / s), (S_, 1 - q / s), (PS_, (s - q) / s**2)])
c.check("Gang of Four from the definition equal CS=Q, T=Q/s, S=1-Q/s, PS=(s-Q)/s^2", ok_maps,
        f"S={sp.factor(S_)}, PS={sp.factor(PS_)}, CS={sp.factor(CS_)}, T={sp.factor(T_)}")
c.check("C = sQ/(s-Q)", sp.simplify(C - s * q / (s - q)) == 0, f"C={sp.factor(C)}")

# Youla Bezout identity used by method 3
c.check("Bezout N X + M Y = 1 for N=1/(s+1), M=s/(s+1), X=Y=1",
        sp.simplify(1 / (s + 1) + s / (s + 1) - 1) == 0, "")


# ---------------------------------------------------------------- 2. random instances in four categories
def rand_pos():
    choice = rng.integers(0, 4)
    if choice == 0:
        return sp.Rational(1, 100)  # edge: slow pole / light damping
    return sp.Rational(int(rng.integers(1, 40)), int(rng.integers(1, 8)))


def hurwitz_den(k):
    d = sp.Integer(1)
    deg = 0
    while deg < k:
        if k - deg >= 2 and rng.random() < 0.5:
            d *= s**2 + rand_pos() * s + rand_pos()
            deg += 2
        else:
            d *= s + rand_pos()
            deg += 1
    return sp.expand(d)


def unstable_den(k):
    kind = rng.integers(0, 3)
    a = rand_pos()
    if kind == 0:
        bad_f, bdeg = s - a, 1  # real RHP pole
    elif kind == 1:
        bad_f, bdeg = s**2 + a, 2  # imaginary-axis poles
    else:
        bad_f, bdeg = s**2 - a * s + rand_pos(), 2  # complex RHP poles
    rest = hurwitz_den(max(k - bdeg, 0)) if k - bdeg > 0 else sp.Integer(1)
    return sp.expand(bad_f * rest)


def rand_poly(deg):
    if deg < 0:
        return sp.Integer(0)
    return sum(sp.Rational(int(rng.integers(-9, 10)), int(rng.integers(1, 5))) * s**i for i in range(deg + 1))


def num_with(d, q0, q1):
    """numerator n with deg n <= deg d, n(0)/d(0)=q0, Q'(0)=q1 (exact)."""
    k = sp.Poly(d, s).degree()
    d0 = d.subs(s, 0)
    d1 = sp.diff(d, s).subs(s, 0)
    n0 = q0 * d0
    n1 = q1 * d0 + q0 * d1  # Q'(0) = (n1 d0 - n0 d1)/d0^2
    tail = rand_poly(k - 2) if k >= 2 else sp.Integer(0)
    if k >= 2 and rng.random() < 0.5:  # bias to biproper Q
        tail = tail + sp.Rational(int(rng.integers(1, 6))) * s ** (k - 2)
    return sp.expand(n0 + n1 * s + s**2 * tail)


cats = {"A_ok": [], "B_dQ0_ne_1": [], "C_Q0_ne_0": [], "D_Q_unstable": []}
for _ in range(45):
    k = int(rng.integers(1, 5))
    d = hurwitz_den(k)
    cats["A_ok"].append((num_with(d, 0, 1), d))
for _ in range(45):
    k = int(rng.integers(1, 5))
    d = hurwitz_den(k)
    delta = [sp.Rational(1, 1000), -sp.Rational(1, 1000), sp.Integer(-1), sp.Rational(int(rng.integers(-20, 20)) or 3, 7)][int(rng.integers(0, 4))]
    cats["B_dQ0_ne_1"].append((num_with(d, 0, 1 + delta), d))
for _ in range(45):
    k = int(rng.integers(1, 5))
    d = hurwitz_den(k)
    q0 = [sp.Rational(1, 1000), -sp.Rational(1, 1000), sp.Rational(int(rng.integers(1, 20)), 3)][int(rng.integers(0, 3))]
    q1 = [sp.Integer(1), sp.Rational(int(rng.integers(-5, 6)), 2)][int(rng.integers(0, 2))]
    cats["C_Q0_ne_0"].append((num_with(d, q0, q1), d))
for _ in range(45):
    k = int(rng.integers(1, 5))
    d = unstable_den(k)
    cats["D_Q_unstable"].append((num_with(d, 0, 1), d))

results = {}
disagree = 0
for name, lst in cats.items():
    res = []
    for nq, dq in lst:
        a1, _ = stable_by_definition(nq, dq)
        a2 = stable_by_charpoly(nq, dq)
        a3 = youla_param_stable(nq, dq)
        if not (a1 == a2 == a3):
            disagree += 1
        res.append(a1)
    results[name] = res

# sanity on the generators themselves: claimed conditions hold / fail as intended (exact)
gen_ok = True
for nq, dq in cats["A_ok"]:
    Qe = nq / dq
    gen_ok &= sp.simplify(Qe.subs(s, 0)) == 0 and sp.simplify(sp.diff(Qe, s).subs(s, 0)) == 1 and in_RHinf(nq, dq)
c.check("generator: category A instances satisfy Q in RH_inf, Q(0)=0, Q'(0)=1 exactly", gen_ok, f"n={len(cats['A_ok'])}")

c.check("three independent stability tests (definition / char poly / Youla Q1) agree on every instance",
        disagree == 0, f"disagreements={disagree} of {sum(len(v) for v in cats.values())}")
c.check("sufficiency: every Q with Q in RH_inf, Q(0)=0, Q'(0)=1 is internally stabilizing",
        all(results["A_ok"]), f"{sum(results['A_ok'])}/{len(results['A_ok'])} stable")
c.check("necessity of Q'(0)=1: Q(0)=0 but Q'(0)!=1 (incl. 1+-1e-3 exact) never stabilizes",
        not any(results["B_dQ0_ne_1"]), f"{sum(results['B_dQ0_ne_1'])}/{len(results['B_dQ0_ne_1'])} stable")
c.check("necessity of Q(0)=0: Q(0)!=0 (incl. +-1e-3 exact) never stabilizes",
        not any(results["C_Q0_ne_0"]), f"{sum(results['C_Q0_ne_0'])}/{len(results['C_Q0_ne_0'])} stable")
c.check("necessity of Q stable: unstable/jw-pole Q with Q(0)=0,Q'(0)=1 never stabilizes",
        not any(results["D_Q_unstable"]), f"{sum(results['D_Q_unstable'])}/{len(results['D_Q_unstable'])} stable")

# controller properness and well-posedness for category A
prop_ok = True
for nq, dq in cats["A_ok"]:
    nc, dc = controller(nq, dq)
    prop_ok &= nc.degree() <= dc.degree()
c.check("C proper for every admissible Q (well-posed with strictly proper P)", prop_ok, "deg nc <= deg dc")

# ---------------------------------------------------------------- 3. the stated example and special/limiting cases
nq_ex, dq_ex = s, sp.expand((s + 1) ** 2)
Qex = nq_ex / dq_ex
c.check("example Q=s/(s+1)^2: Q(0)=0, Q'(0)=1, in RH_inf",
        Qex.subs(s, 0) == 0 and sp.simplify(sp.diff(Qex, s).subs(s, 0)) == 1 and in_RHinf(nq_ex, dq_ex), "")
c.check("example Q=s/(s+1)^2 internally stabilizing (definition)", stable_by_definition(nq_ex, dq_ex)[0],
        f"C={sp.factor(controller(nq_ex, dq_ex)[0].as_expr() / controller(nq_ex, dq_ex)[1].as_expr())}")

# Q = a s/(s+a) <-> C = a (pure gain on integrator): stable iff a>0; Q(0)=0, Q'(0)=1 for every a
gain_ok = True
for a in [sp.Rational(1, 1000), 1, 50, -sp.Rational(1, 1000), -1, -50]:
    nq, dq = a * s, s + a
    nc, dc = controller(nq, dq)
    gain_ok &= sp.simplify(nc.as_expr() / dc.as_expr() - a) == 0
    gain_ok &= stable_by_definition(nq, dq)[0] == (a > 0)
c.check("limiting family Q=a s/(s+a) gives C=a, stable iff a>0 (so RH_inf condition is what fails for a<0)", gain_ok, "")
c.check("special case Q=0 (C=0, open-loop integrator) is not stabilizing",
        not stable_by_definition(sp.Integer(0), sp.Integer(1))[0], "PS=1/s")
c.check("special case Q=1 (constant, Q(0)!=0) is not stabilizing",
        not stable_by_definition(sp.Integer(1), sp.Integer(1))[0], "T=1/s")

# dimension / time-scaling sanity: Q has units of C (1/time), so Q_w(s)=w Q(s/w) keeps Q'(0)=1 and stability,
# whereas Q(s/w) (no w factor) has Q'(0)=1/w and must fail for w != 1
w = 7
nq_w, dq_w = sp.expand(w * nq_ex.subs(s, s / w) * w**2), sp.expand(dq_ex.subs(s, s / w) * w**2)
nq_bad, dq_bad = sp.expand(nq_ex.subs(s, s / w) * w**2), sp.expand(dq_ex.subs(s, s / w) * w**2)
c.check("units: w*Q(s/w) still stabilizing, Q(s/w) not (Q'(0) is dimensionless)",
        stable_by_definition(nq_w, dq_w)[0] and not stable_by_definition(nq_bad, dq_bad)[0], f"w={w}")

# ---------------------------------------------------------------- 4. dense frequency grid & time simulation
wgrid = np.logspace(-6, 6, 200000)
jw = 1j * wgrid


def four_maps_freq(qv):
    Pv = 1 / jw
    Cv = qv / (1 - Pv * qv)
    Sv = 1 / (1 + Pv * Cv)
    return {"S": Sv, "PS": Pv * Sv, "CS": Cv * Sv, "T": Pv * Cv * Sv}


m_ok = four_maps_freq(jw / (jw + 1) ** 2)
peaks = {k: float(np.max(np.abs(v))) for k, v in m_ok.items()}
c.check("example: all four |maps| bounded on 2e5-point grid 1e-6..1e6 rad/s", max(peaks.values()) < 10,
        ", ".join(f"{k}={v:.3g}" for k, v in peaks.items()))
m_bad = four_maps_freq(2 * jw / (jw + 1) ** 2)  # Q'(0)=2
c.check("Q'(0)=2 counterpart: |PS(j1e-6)| ~ 1/w blows up", abs(m_bad["PS"][0]) > 1e5, f"|PS|={abs(m_bad['PS'][0]):.3g}")

tt = np.linspace(0, 60, 6001)
# PS for example (from definition, reduced): compute numerically via sympy then simulate
nc, dc = controller(nq_ex, dq_ex)
psn, psd = reduced(dc.as_expr(), sp.expand(s * dc.as_expr() + nc.as_expr()))
_, y_ok = signal.step((np.array(psn.all_coeffs(), float), np.array(psd.all_coeffs(), float)), T=tt)
nc2, dc2 = controller(2 * s, dq_ex)
psn2, psd2 = reduced(dc2.as_expr(), sp.expand(s * dc2.as_expr() + nc2.as_expr()))
_, y_bad = signal.step((np.array(psn2.all_coeffs(), float), np.array(psd2.all_coeffs(), float)), T=tt)
c.check("time sim: input-disturbance step response settles for example (PS(0)=2), ramps for Q'(0)=2",
        abs(y_ok[-1] - 2) < 1e-3 and abs(y_bad[-1]) > 20, f"y_ok(60)={y_ok[-1]:.4f}, y_bad(60)={y_bad[-1]:.3g}")

c.finish()
