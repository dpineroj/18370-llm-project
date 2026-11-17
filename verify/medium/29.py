"""Verify 1.29.medium: delta*u = u (distributionally, pointwise at Lebesgue points) and zero-state y(t) = int_0^t h(t-tau) u(tau) dtau."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.29.medium")
rng = np.random.default_rng(29)

# ======================================================================
# Part 1: sifting identity
# ======================================================================
def u_cont(t):  # causal, continuous everywhere (u(0)=0)
    return np.where(t >= 0, t * np.exp(-t) * np.cos(3 * t) + np.sin(t) ** 2, 0.0)


def u_jump(t):  # causal, jumps at t=0 and t=2
    t = np.asarray(t, dtype=float)
    return np.where(t < 0, 0.0, np.where(t < 2, 1.0 + 0.5 * t, -0.7 + np.cos(t)))


def sift_rect(u, t, eps, shape="sym"):
    """int delta_eps(t - tau) u(tau) dtau with rectangular rho on [-1,1] (sym) or [0,1] (one-sided)."""
    if shape == "sym":
        lo, hi, h = t - eps, t + eps, 1.0 / (2 * eps)
    else:  # rho = 1 on [0,1]: delta_eps(t-tau) nonzero for tau in [t-eps, t]
        lo, hi, h = t - eps, t, 1.0 / eps
    pts = [p for p in (0.0, 2.0) if lo < p < hi]
    return h * quad(lambda s: float(u(s)), lo, hi, points=pts or None, limit=200, epsabs=1e-13)[0]


# (1a) pointwise convergence at continuity points
errs = []
for t0 in [0.0, 0.3, 1.7, 4.2]:
    e = [abs(sift_rect(u_cont, t0, eps) - float(u_cont(t0))) for eps in (1e-1, 1e-2, 1e-3)]
    errs.append(e)
errs = np.array(errs)
c.check("sifting: delta_eps*u(t) -> u(t) at continuity points (error shrinks 10x+, < 5e-4 at eps=1e-3; kink at t=0 gives O(eps))",
        np.all(errs[:, 2] < 5e-4) and np.all(errs[:, 0] >= 10 * errs[:, 2]), f"errors eps=1e-1: {errs[:, 0]}, eps=1e-3: {errs[:, 2]}")

# (1b) Lebesgue-point bound inequality of Part 1(b) for the symmetric rectangle (sup rho = 1/2)
bound_bad = 0
for t0 in rng.uniform(-1, 5, size=40):
    for eps in (0.5, 0.1, 0.01):
        lhs = abs(sift_rect(u_jump, t0, eps) - float(u_jump(t0)))
        pts = [p for p in (0.0, 2.0) if t0 - eps < p < t0 + eps]
        avg = quad(lambda s: abs(float(u_jump(s)) - float(u_jump(t0))), t0 - eps, t0 + eps,
                   points=pts or None, limit=200)[0] / (2 * eps)
        if lhs > 2 * 0.5 * avg + 1e-10:
            bound_bad += 1
c.check("Part 1(b) estimate |delta_eps*u - u| <= 2 sup(rho) * mean|u - u(t)| holds (120 cases)",
        bound_bad == 0, f"violations={bound_bad}")

# (1c) jump: symmetric rho -> midpoint, exactly via sympy for unit step at 0
eps_s, tau = sp.symbols("epsilon tau", positive=True)
sym_val = sp.integrate(1 / (2 * eps_s), (tau, 0, eps_s))  # step is 1 on [0, eps], window [-eps, eps]
c.check("jump: symmetric rho at t=0 of unit step gives exactly 1/2 (not u(0)=1)",
        sp.simplify(sym_val - sp.Rational(1, 2)) == 0, f"value = {sym_val}")
one_sided = sift_rect(u_jump, 2.0, 1e-4, shape="one")
c.check("jump: one-sided rho at t=2 gives left limit 2.0, showing pointwise value depends on rho at jumps",
        abs(one_sided - 2.0) < 1e-3 and abs(sift_rect(u_jump, 2.0, 1e-4) - 0.5 * (2.0 + (-0.7 + np.cos(2)))) < 1e-3,
        f"one-sided={one_sided:.6f}, symmetric={sift_rect(u_jump, 2.0, 1e-4):.6f}")


# (1d) distributional: <delta_eps*u, phi> -> <u, phi> even for discontinuous u
def phi(t):
    a, b = -0.5, 3.0
    t = np.asarray(t, dtype=float)
    s = (t - a) / (b - a)
    out = np.zeros_like(t)
    msk = (s > 0) & (s < 1)
    out[msk] = np.exp(-1 / (s[msk] * (1 - s[msk])))
    return out


tg = np.linspace(-1, 4, 200001)
dt = tg[1] - tg[0]
ug = u_jump(tg)
ref = np.sum(ug * phi(tg)) * dt
dist_err = []
for eps in (0.1, 0.01, 0.001):
    n = int(round(eps / dt))
    ker = np.ones(2 * n + 1) / (2 * n + 1)  # symmetric rectangle, unit area
    sm = np.convolve(ug, ker, mode="same")
    dist_err.append(abs(np.sum(sm * phi(tg)) * dt - ref))
c.check("distributional: <delta_eps*u, phi> -> <u, phi> for discontinuous causal u",
        dist_err[-1] < 1e-6 * max(1.0, abs(ref)) and dist_err[0] > dist_err[-1],
        f"errors={[format(e, '.2e') for e in dist_err]}, <u,phi>={ref:.6f}")

# ======================================================================
# Part 2: Step 2 estimate for u_Delta -> u
# ======================================================================
a_, b_ = -0.5, 3.0
tq = np.linspace(a_, b_, 400001)
dphi = np.max(np.abs(np.gradient(phi(tq), tq[1] - tq[0])))
u_phi = quad(lambda s: float(u_jump(s)) * float(phi(np.array([s]))[0]), 0, b_, points=[2.0], limit=400)[0]
step2_bad = 0
s2_errs = []
for Delta in (0.2, 0.05, 0.01):
    K = int(np.ceil(b_ / Delta)) + 1
    tot = 0.0
    for kk in range(K):
        lo, hi = kk * Delta, (kk + 1) * Delta
        uk = quad(lambda s: float(u_jump(s)), lo, hi, points=[2.0] if lo < 2 < hi else None)[0] / Delta
        tot += uk * Delta * float(phi(np.array([kk * Delta]))[0])
    err = abs(tot - u_phi)
    bnd = Delta * dphi * quad(lambda s: abs(float(u_jump(s))), 0, abs(b_) + Delta, points=[2.0])[0]
    s2_errs.append(err)
    if err > bnd:
        step2_bad += 1
c.check("Step 2 bound |<u_D,phi>-<u,phi>| <= D*|phi'|_inf*int|u| holds and error -> 0",
        step2_bad == 0 and s2_errs[-1] < s2_errs[0], f"errs={[format(e, '.2e') for e in s2_errs]}")


# ======================================================================
# Convolution formula vs independent ODE simulation (random state-space systems)
# ======================================================================
def conv_formula(A, B, C, u, t, brk=()):
    h = lambda s: (C @ expm(A * s) @ B).item()
    pts = [p for p in brk if 0 < p < t]
    return quad(lambda tau: h(t - tau) * float(u(tau)), 0, t, points=pts or None, limit=200,
                epsabs=1e-11, epsrel=1e-10)[0]


def simulate(A, B, C, D, u, t_eval, brk=()):
    """Zero-state simulation of xdot = Ax + Bu, piecewise across input discontinuities."""
    edges = [0.0] + sorted(p for p in brk if 0 < p < t_eval[-1]) + [t_eval[-1]]
    x = np.zeros(A.shape[0])
    ys = {}
    for lo, hi in zip(edges[:-1], edges[1:]):
        te = sorted(set([tt for tt in t_eval if lo <= tt <= hi] + [hi]))  # always end at hi
        sol = solve_ivp(lambda tt, xx: A @ xx + B[:, 0] * float(u(np.array([min(max(tt, lo + 1e-14), hi - 1e-14)]))[0]),
                        (lo, hi), x, t_eval=te, rtol=1e-11, atol=1e-13, method="DOP853")
        for tt, xx in zip(sol.t, sol.y.T):
            ys[tt] = float((C @ xx)[0]) + D * float(u(np.array([tt]))[0])
        x = sol.y[:, -1]
    return np.array([ys[tt] for tt in t_eval])


ode_err = 0.0
t_eval = [0.4, 1.3, 2.0 + 1e-3, 3.1]
for trial in range(8):
    n = 1 + trial % 3
    A = rng.normal(size=(n, n)) - (0.5 if trial % 2 else -0.3) * np.eye(n)  # includes unstable A
    B = rng.normal(size=(n, 1))
    C = rng.normal(size=(1, n))
    for u in (u_cont, u_jump):
        ys = simulate(A, B, C, 0.0, u, t_eval, brk=(2.0,))
        yc = np.array([conv_formula(A, B, C, u, tt, brk=(2.0,)) for tt in t_eval])
        ode_err = max(ode_err, np.max(np.abs(ys - yc)) / (1 + np.max(np.abs(ys))))
c.check("y = int_0^t h(t-tau)u(tau)dtau matches ODE simulation (8 random systems incl. unstable, 2 inputs)",
        ode_err < 1e-6, f"max rel err={ode_err:.2e}")

# Step 3: Riemann-sum response y_Delta -> y
A = np.array([[0.0, 1.0], [-4.0, -0.6]])
B = np.array([[0.0], [1.0]])
C = np.array([[1.0, 0.3]])
t0 = 2.7
y_true = conv_formula(A, B, C, u_jump, t0, brk=(2.0,))
rs_err = []
for Delta in (0.1, 0.01, 0.001):
    K = int(np.floor(t0 / Delta)) + 1
    tot = 0.0
    for kk in range(K):
        lo, hi = kk * Delta, (kk + 1) * Delta
        uk = quad(lambda s: float(u_jump(s)), lo, hi, points=[2.0] if lo < 2 < hi else None)[0] / Delta
        if t0 - kk * Delta >= 0:
            tot += uk * Delta * (C @ expm(A * (t0 - kk * Delta)) @ B).item()
    rs_err.append(abs(tot - y_true))
c.check("Riemann sum sum u_k*Delta*h(t-k*Delta) -> convolution as Delta -> 0 (first order: ~10x per decade)",
        rs_err[-1] < 2e-2 * rs_err[0] and rs_err[-1] < 2e-3, f"errs={[format(e, '.2e') for e in rs_err]}")

# ======================================================================
# Exact symbolic check against ODE and Laplace transform (exact rational a, w for speed)
# ======================================================================
t, s_ = sp.symbols("t s", positive=True)
a, w = sp.Rational(1, 2), sp.Integer(2)
taus = sp.symbols("tau", positive=True)
h_sym = sp.exp(-a * t) * sp.sin(w * t)
u_sym = t
y_conv = sp.integrate((h_sym.subs(t, t - taus) * u_sym.subs(t, taus)), (taus, 0, t))
# h is impulse response of G(s) = w/((s+a)^2 + w^2): y'' + 2a y' + (a^2+w^2) y = w u, y(0)=y'(0)=0
ode_res = sp.simplify(sp.diff(y_conv, t, 2) + 2 * a * sp.diff(y_conv, t) + (a**2 + w**2) * y_conv - w * u_sym)
ic = (sp.simplify(y_conv.subs(t, 0)), sp.simplify(sp.diff(y_conv, t).subs(t, 0)))
c.check("symbolic: convolution satisfies y''+2a y'+(a^2+w^2)y = w u with zero ICs (h = e^{-at} sin wt, u = t)",
        ode_res == 0 and ic == (0, 0), f"residual={ode_res}, ICs={ic}")
Y = sp.laplace_transform(y_conv, t, s_, noconds=True)
c.check("symbolic: L{y} = L{h} L{u}",
        sp.simplify(Y - w / ((s_ + a) ** 2 + w**2) / s_**2) == 0, f"Y={sp.simplify(Y)}")

# ======================================================================
# Time invariance and causality (via simulation, not the formula)
# ======================================================================
A = np.array([[-0.2, 1.0], [-1.0, -0.4]])
B = np.array([[1.0], [0.5]])
C = np.array([[0.7, -1.0]])
T0 = 0.8
u_sh = lambda tt: u_jump(np.asarray(tt) - T0)
tv = [1.5, 2.5, 3.3, 4.0]
y1 = simulate(A, B, C, 0.0, u_jump, [x - T0 for x in tv], brk=(2.0,))
y2 = simulate(A, B, C, 0.0, u_sh, tv, brk=(T0, 2.0 + T0))
c.check("time invariance: shifting input by T0 shifts output by T0", np.max(np.abs(y1 - y2)) < 1e-7,
        f"max diff={np.max(np.abs(y1 - y2)):.2e}")
u_mod = lambda tt: np.where(np.asarray(tt) > 1.5, 5.0 * np.sin(7 * np.asarray(tt)), u_jump(tt))
ya = conv_formula(A, B, C, u_jump, 1.5)  # formula truncated at upper limit t
yb = simulate(A, B, C, 0.0, u_mod, [1.0, 1.5])[-1]  # physical system driven by the modified input
yfull = quad(lambda tau: (C @ expm(A * (1.5 - tau)) @ B).item() * float(u_mod(tau)), 0, 3.0, limit=400)[0]
c.check("causality: y(1.5) under input modified after 1.5 equals int_0^t formula, not an integral extended past t",
        abs(ya - yb) < 1e-8 and abs(yfull - yb) > 1e-3, f"int_0^t={ya:.10f}, sim={yb:.10f}, int_0^3 (no causal h)={yfull:.6f}")

# ======================================================================
# Limiting cases
# ======================================================================
# (i) input -> delta: narrow unit-area pulse gives y -> h
A = np.array([[-1.0, 2.0], [-2.0, -0.5]])
B = np.array([[1.0], [0.0]])
C = np.array([[1.0, 1.0]])
pul_err = []
for w_ in (1e-1, 1e-2, 1e-3):
    up = lambda tt, w_=w_: np.where((np.asarray(tt) >= 0) & (np.asarray(tt) < w_), 1.0 / w_, 0.0)
    yv = simulate(A, B, C, 0.0, up, [0.5, 1.0, 2.0], brk=(w_,))
    hv = np.array([(C @ expm(A * tt) @ B).item() for tt in (0.5, 1.0, 2.0)])
    pul_err.append(np.max(np.abs(yv - hv)))
c.check("limit u -> delta: zero-state response to narrow unit pulse -> h(t)", pul_err[-1] < 2e-3 and pul_err[-1] < pul_err[0],
        f"errs={[format(e, '.2e') for e in pul_err]}")

# (ii) feedthrough: h = D delta + h_r gives y = D u + h_r*u
D = 0.8
yfd = simulate(A, B, C, D, u_cont, [0.7, 1.9, 3.4])
yrm = np.array([D * float(u_cont(np.array([tt]))[0]) + conv_formula(A, B, C, u_cont, tt) for tt in (0.7, 1.9, 3.4)])
c.check("remark: with feedthrough D, y = D u + h_r*u matches simulation", np.max(np.abs(yfd - yrm)) < 1e-7,
        f"max diff={np.max(np.abs(yfd - yrm)):.2e}")

# (iii) y(t) = 0 for t <= 0 and y continuous at 0+ for locally bounded h
y_small = conv_formula(A, B, C, u_jump, 1e-6)
c.check("limit t -> 0+: y(t) -> 0 (zero initial state)", abs(y_small) < 1e-5, f"y(1e-6)={y_small:.3e}")

# ======================================================================
# Units / DC-gain sanity: [h] = [y]/([u][time]); int_0^inf h = G(0) = steady-state step response
# ======================================================================
A = np.array([[-1.0, 0.5], [0.0, -2.0]])
B = np.array([[1.0], [1.0]])
C = np.array([[2.0, -1.0]])
G0 = (-C @ np.linalg.solve(A, B)).item()
ystep = conv_formula(A, B, C, lambda tt: np.ones_like(np.asarray(tt, dtype=float)), 40.0)
c.check("units/DC gain: step response via convolution -> G(0) = -C A^{-1} B", abs(ystep - G0) < 1e-8,
        f"y(40)={ystep:.10f}, G(0)={G0:.10f}")

c.finish()
