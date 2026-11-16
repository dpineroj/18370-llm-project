"""Verify 1.4.medium: ||G*u||_1 <= ||G||_1 ||u||_1 for G, u in L1(R) (claim: TRUE, equality for nonneg)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import integrate, signal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.4.medium")
rng = np.random.default_rng(20261116)


# ---------------------------------------------------------------------------
# 1. EXACT discretization: piecewise-constant G, u on a common grid of step h.
#    G*u is then exactly piecewise linear with node values h*conv(g,u); its L1
#    norm is computed exactly segment by segment (handling zero crossings).
# ---------------------------------------------------------------------------
def pl_l1(v, h):
    """Exact L1 norm of the piecewise-linear function with node values v, spacing h."""
    y0, y1 = v[:-1], v[1:]
    a0, a1 = np.abs(y0), np.abs(y1)
    same = y0 * y1 >= 0
    den = np.where(a0 + a1 > 0, a0 + a1, 1.0)
    seg = np.where(same, h * (a0 + a1) / 2, h * (y0**2 + y1**2) / (2 * den))
    return float(seg.sum())


def pc_case(g, u, h):
    conv = np.convolve(g, u)
    nodes = np.concatenate([[0.0], h * conv, [0.0]])
    lhs = pl_l1(nodes, h)
    rhs = (h * np.abs(g).sum()) * (h * np.abs(u).sum())
    return lhs, rhs


# Independent check of the node formula: direct quadrature of (G*u)(t) at random t.
def pc_eval(coefs, off, h, x):
    k = np.floor((x - off) / h).astype(int)
    out = np.zeros_like(x, dtype=float)
    ok = (k >= 0) & (k < len(coefs))
    out[ok] = coefs[k[ok]]
    return out


g0 = rng.standard_normal(7)
u0 = rng.standard_cauchy(5)
h0, aG, aU = 0.3, -1.1, 0.7  # non-causal offsets
conv0 = np.convolve(g0, u0)
max_err = 0.0
for t in rng.uniform(aG + aU - 0.2, aG + aU + 12 * h0 + 0.2, 25):
    brk = sorted(set(list(aG + h0 * np.arange(8)) + list(t - aU - h0 * np.arange(6))))
    direct = 0.0
    for lo, hi in zip(brk[:-1], brk[1:]):
        direct += integrate.quad(lambda s: pc_eval(g0, aG, h0, np.array([s]))[0]
                                 * pc_eval(u0, aU, h0, np.array([t - s]))[0], lo, hi)[0]
    # node formula: piecewise linear interpolation of h*conv at aG+aU+j*h
    nodes = np.concatenate([[0.0], h0 * conv0, [0.0]])
    xs = aG + aU + h0 * np.arange(len(nodes))
    formula = np.interp(t, xs, nodes, left=0.0, right=0.0)
    max_err = max(max_err, abs(direct - formula))
c.check("piecewise-linear node formula matches direct quadrature of the convolution",
        max_err < 1e-8, f"max |err| = {max_err:.2e} over 25 random t")

# Random falsification: hundreds of instances biased toward edge cases.
worst_ratio = 0.0
n_cases = 0
n_strict = 0
viol = []
kinds = ["gauss", "cauchy", "alternating", "sparse", "near_nonneg", "nonneg_tiny_neg",
         "student", "oscillating", "spike"]
for trial in range(900):
    kind = kinds[trial % len(kinds)]
    n = int(rng.integers(1, 300))
    m = int(rng.integers(1, 300))
    h = float(10 ** rng.uniform(-3, 1))
    if kind == "gauss":
        g, u = rng.standard_normal(n), rng.standard_normal(m)
    elif kind == "cauchy":
        g, u = rng.standard_cauchy(n), rng.standard_cauchy(m)
    elif kind == "alternating":
        g = (-1.0) ** np.arange(n) * rng.exponential(1, n)
        u = (-1.0) ** np.arange(m) * rng.exponential(1, m)
    elif kind == "sparse":
        g = rng.standard_normal(n) * (rng.random(n) < 0.05)
        u = rng.standard_normal(m) * (rng.random(m) < 0.05)
        g[rng.integers(n)] = 1.0
        u[rng.integers(m)] = -2.0
    elif kind == "near_nonneg":
        g = rng.exponential(1, n) - 1e-6 * rng.random(n)
        u = rng.exponential(1, m)
    elif kind == "nonneg_tiny_neg":
        g = rng.exponential(1, n)
        u = -rng.exponential(1, m)  # nonpositive u: still equality
        g[rng.integers(n)] *= -1e-9
    elif kind == "student":
        g, u = rng.standard_t(1.2, n), rng.standard_t(1.2, m)
    elif kind == "oscillating":
        w = rng.uniform(0.5, 3)
        g = np.sin(w * np.arange(n)) * np.exp(-rng.uniform(0, 0.05) * np.arange(n))
        u = np.cos(w * np.arange(m) + rng.uniform(0, 6))
    else:  # spike: huge dynamic range
        g = rng.standard_normal(n) * 10 ** rng.uniform(-6, 6, n)
        u = rng.standard_normal(m) * 10 ** rng.uniform(-6, 6, m)
    lhs, rhs = pc_case(g, u, h)
    n_cases += 1
    r = lhs / rhs
    worst_ratio = max(worst_ratio, r)
    if r > 1 + 1e-10:
        viol.append((kind, r))
    if r < 1 - 1e-6:
        n_strict += 1
c.check("piecewise-constant random instances never violate ||G*u|| <= ||G|| ||u||",
        not viol, f"{n_cases} cases, max ratio = {worst_ratio:.15f}, violations={viol[:3]}")
c.check("sign-changing instances do produce strict inequality (tests are not degenerate)",
        n_strict > 300, f"{n_strict} of {n_cases} strictly < 1")

# Equality for nonnegative (and for nonpositive/nonneg sign-definite pairs).
eq_err = 0.0
for _ in range(200):
    n, m = int(rng.integers(1, 200)), int(rng.integers(1, 200))
    h = float(10 ** rng.uniform(-2, 1))
    g = rng.exponential(1, n) * (rng.random(n) < 0.5)
    g[0] = 1.0
    u = rng.pareto(1.1, m)
    u[-1] = 1.0
    s = rng.choice([1.0, -1.0])
    lhs, rhs = pc_case(g, s * u, h)
    eq_err = max(eq_err, abs(lhs / rhs - 1))
c.check("equality holds (to rounding) for sign-definite G, u (200 random cases)",
        eq_err < 1e-12, f"max |ratio-1| = {eq_err:.2e}")


# ---------------------------------------------------------------------------
# 2. Continuous, non-causal, heavy-tailed families with ANALYTIC convolution:
#    signed Gaussian mixtures and signed Cauchy mixtures (closed under *).
#    L1 norms via integration over R using t = tan(theta) (handles 1/t^2 tails).
# ---------------------------------------------------------------------------
NTH = 40000  # bounded quadrature; exact/equality checks below retain tolerances
DTH = np.pi / NTH
TH = -np.pi / 2 + (np.arange(NTH) + 0.5) * DTH  # midpoint rule covers the full (-pi/2, pi/2)
TT = np.tan(TH)
JAC = 1.0 / np.cos(TH) ** 2


def l1_R(fvals):
    return float(np.sum(np.abs(fvals) * JAC) * DTH)


def gauss(t, mu, s):
    return np.exp(-0.5 * ((t - mu) / s) ** 2) / (s * np.sqrt(2 * np.pi))


def cauchy(t, mu, g):
    return g / (np.pi * ((t - mu) ** 2 + g**2))


def mix(t, comps, base):
    return sum(a * base(t, mu, s) for a, mu, s in comps)


cont_viol, cont_worst, cont_strict = [], 0.0, 0
for trial in range(300):
    fam = "gauss" if trial % 2 == 0 else "cauchy"
    kG, kU = int(rng.integers(1, 5)), int(rng.integers(1, 5))

    def comps(k):
        return [(float(rng.standard_normal() * 10 ** rng.uniform(-1, 1)),
                 float(rng.uniform(-6, 6)), float(10 ** rng.uniform(-0.7, 0.5)))
                for _ in range(k)]

    CG, CU = comps(kG), comps(kU)
    if fam == "gauss":
        Cconv = [(a * b, m1 + m2, np.hypot(s1, s2)) for a, m1, s1 in CG for b, m2, s2 in CU]
        base = gauss
    else:
        Cconv = [(a * b, m1 + m2, s1 + s2) for a, m1, s1 in CG for b, m2, s2 in CU]
        base = cauchy
    nG, nU = l1_R(mix(TT, CG, base)), l1_R(mix(TT, CU, base))
    nC = l1_R(mix(TT, Cconv, base))
    r = nC / (nG * nU)
    cont_worst = max(cont_worst, r)
    if r > 1 + 1e-6:
        cont_viol.append((fam, r))
    if r < 1 - 1e-3:
        cont_strict += 1
c.check("signed Gaussian/Cauchy mixtures (analytic G*u, heavy tails, non-causal) obey bound",
        not cont_viol, f"300 cases, max ratio = {cont_worst:.9f}, viol={cont_viol[:3]}")
c.check("continuous families include many strict cases", cont_strict > 50,
        f"{cont_strict} of 300 strictly < 1")

# Integrator sanity: positive mixtures must give ratio 1 (would fail if quadrature bad).
q_err = 0.0
for base, combine in [(gauss, lambda s1, s2: np.hypot(s1, s2)), (cauchy, lambda s1, s2: s1 + s2)]:
    CG = [(1.3, -2.0, 0.3), (0.4, 3.0, 1.5)]
    CU = [(2.0, 1.0, 0.25), (0.1, -4.0, 2.0)]
    Cconv = [(a * b, m1 + m2, combine(s1, s2)) for a, m1, s1 in CG for b, m2, s2 in CU]
    nG, nU, nC = (l1_R(mix(TT, C, base)) for C in (CG, CU, Cconv))
    q_err = max(q_err, abs(nG - 1.7), abs(nU - 2.1), abs(nC - 1.7 * 2.1))
c.check("quadrature on R reproduces exact L1 norms of positive mixtures (equality case)",
        q_err < 1e-5, f"max abs err = {q_err:.2e}")


# ---------------------------------------------------------------------------
# 3. Generic smooth / discontinuous signed functions with no closed form:
#    fine-grid FFT convolution.
# ---------------------------------------------------------------------------
L, hh = 40.0, 2e-3
x = np.arange(-L, L, hh)
funcs = [
    lambda t: np.sin(3 * t) * np.exp(-t**2),
    lambda t: t * np.exp(-np.abs(t)),
    lambda t: np.sign(t) * np.exp(-np.abs(t)),
    lambda t: np.where(t > 0, np.exp(-2 * t) * np.cos(5 * t), 0.0),  # causal
    lambda t: np.where(t < 0, np.exp(t) * (1 - 3 * t), 0.0) - 0.2 * np.where(np.abs(t) < 1, 1.0, 0.0),
    lambda t: np.cos(2 * t) / (1 + t**2),
    lambda t: np.where((t > 0) & (t < 1), 1.0, 0.0) - np.where((t >= 1) & (t < 2), 1.0, 0.0),
]
fft_worst, fft_bad = 0.0, []
for i, f in enumerate(funcs):
    for j, gfun in enumerate(funcs):
        G, U = f(x), gfun(x)
        conv = signal.fftconvolve(G, U) * hh
        lhs = np.abs(conv).sum() * hh
        rhs = np.abs(G).sum() * hh * np.abs(U).sum() * hh
        r = lhs / rhs
        fft_worst = max(fft_worst, r)
        if r > 1 + 1e-9:
            fft_bad.append((i, j, r))
c.check("49 pairs of generic signed functions (FFT, fine grid) obey bound",
        not fft_bad, f"max ratio = {fft_worst:.9f}, viol={fft_bad[:3]}")


# ---------------------------------------------------------------------------
# 4. Exact sympy cases.
# ---------------------------------------------------------------------------
t, tau = sp.symbols("t tau", real=True)
tp = sp.symbols("t_p", positive=True)

# Equality: G = e^{-t}1(t>0), u = e^{-2t}1(t>0) (causal, nonnegative).
conv_pos = sp.simplify(sp.integrate(sp.exp(-tau) * sp.exp(-2 * (tp - tau)), (tau, 0, tp)))
lhs_eq = sp.integrate(conv_pos, (tp, 0, sp.oo))  # conv is 0 for t<0, >=0 for t>0
rhs_eq = sp.integrate(sp.exp(-t), (t, 0, sp.oo)) * sp.integrate(sp.exp(-2 * t), (t, 0, sp.oo))
pos_ok = sp.simplify(conv_pos - (sp.exp(-tp) - sp.exp(-2 * tp))) == 0
c.check("sympy equality case: ||e^{-t}1 * e^{-2t}1||_1 == 1 * 1/2",
        pos_ok and sp.simplify(lhs_eq - rhs_eq) == 0, f"lhs={lhs_eq}, rhs={rhs_eq}")

# Strict: G = 1_[0,1) - 1_[1,2), u = 1_[0,1). Compute (G*u)(t)=int_{t-1}^{t} G(s) ds exactly.
def Gint(a, b):
    """int_a^b G for numeric-free symbolic piecewise endpoints, via sympy Piecewise."""
    s = sp.symbols("s", real=True)
    Gs = sp.Piecewise((1, (s >= 0) & (s < 1)), (-1, (s >= 1) & (s < 2)), (0, True))
    return sp.integrate(Gs, (s, a, b))


conv_box = sp.piecewise_fold(Gint(t - 1, t))
lhs_box = sp.integrate(sp.Abs(conv_box), (t, -1, 4))
rhs_box = 2 * 1
c.check("sympy strict case: ||(1_[0,1)-1_[1,2)) * 1_[0,1)||_1 = 3/2 < 2",
        sp.nsimplify(lhs_box) == sp.Rational(3, 2) and sp.Rational(3, 2) < rhs_box,
        f"lhs={sp.nsimplify(lhs_box)}, rhs={rhs_box}")
# Cross-check the same strict case against the exact piecewise-linear method.
lhs_pc, rhs_pc = pc_case(np.array([1.0, -1.0]), np.array([1.0, 0.0]), 1.0)
c.check("exact PL method agrees with sympy on strict box case", abs(lhs_pc - 1.5) < 1e-14
        and abs(rhs_pc - 2.0) < 1e-14, f"PL lhs={lhs_pc}, rhs={rhs_pc}")

# Strict, non-causal: G = sign(t) e^{-|t|}, u = e^{-|t|}. Exact convolution for t>0.
conv_t = (sp.integrate(-sp.exp(tau) * sp.exp(-(tp - tau)), (tau, -sp.oo, 0))
          + sp.integrate(sp.exp(-tau) * sp.exp(-(tp - tau)), (tau, 0, tp))
          + sp.integrate(sp.exp(-tau) * sp.exp(tp - tau), (tau, tp, sp.oo)))
conv_t = sp.simplify(conv_t)  # = t e^{-t} >= 0 for t>0; G*u is odd
lhs_odd = 2 * sp.integrate(conv_t, (tp, 0, sp.oo))
rhs_odd = 2 * 2
c.check("sympy strict non-causal case: ||sign(t)e^{-|t|} * e^{-|t|}||_1 = 2 < 4",
        sp.simplify(conv_t - tp * sp.exp(-tp)) == 0 and lhs_odd == 2 and lhs_odd < rhs_odd,
        f"(G*u)(t>0)={conv_t}, lhs={lhs_odd}, rhs={rhs_odd}")

c.finish()
