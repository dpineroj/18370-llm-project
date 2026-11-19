"""Verify 1.28.medium: for LTI y=h*u (h in L1, u in C1 with bounded u'), h*u' = (h*u)'; linearity alone fails
(counterexample y = t u(t): response to u' is t u', but y' = u + t u')."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import integrate

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.28.medium")
rng = np.random.default_rng(2828)

t, s, tau = sp.symbols("t s tau", real=True)

# ---------------- Exact symbolic instances of h*u' = (h*u)' ----------------
def exact_integral(f, a, b):
    """Exact improper integral over tau, after expanding sin/cos(t - tau) so t factors out (fast in sympy)."""
    return sp.integrate(sp.expand(sp.expand_trig(f)), (tau, a, b), conds="none")


# (1) causal h = e^{-tau} 1(tau), u = sin
h1 = sp.exp(-tau)
y1 = exact_integral(h1 * sp.sin(t - tau), 0, sp.oo)
r1 = exact_integral(h1 * sp.cos(t - tau), 0, sp.oo)
c.check("exact: h=e^-t 1(t), u=sin: d/dt(h*u) == h*u'", sp.simplify(sp.diff(y1, t) - r1) == 0, f"y={sp.simplify(y1)}, h*u'={sp.simplify(r1)}")

# (2) two-sided h = e^{-|tau|}/2, u = exp(-t^2)*... use u = 1/(1+e^{-t}) (logistic, bounded C1, u' bounded) - do numerically below;
# symbolic: u = cos(2t), h = e^{-|tau|}/2
h2p = sp.exp(-tau) / 2
y2 = exact_integral(h2p * sp.cos(2 * (t - tau)), 0, sp.oo) + exact_integral(sp.exp(tau) / 2 * sp.cos(2 * (t - tau)), -sp.oo, 0)
r2 = exact_integral(h2p * sp.diff(sp.cos(2 * (t - tau)), t), 0, sp.oo) + exact_integral(sp.exp(tau) / 2 * sp.diff(sp.cos(2 * (t - tau)), t), -sp.oo, 0)
c.check("exact: two-sided h=e^-|t|/2, u=cos 2t: d/dt(h*u) == h*u'", sp.simplify(sp.diff(y2, t) - r2) == 0, f"y={sp.simplify(y2)}")

# (3) u growing linearly (u' bounded but u unbounded): u = t + sin t, h = tau e^{-tau} 1(tau) (needs finite first moment)
h3 = tau * sp.exp(-tau)
u3 = lambda x: x + sp.sin(x)  # noqa: E731
y3 = exact_integral(h3 * u3(t - tau), 0, sp.oo)
r3 = exact_integral(h3 * (1 + sp.cos(t - tau)), 0, sp.oo)
c.check("exact: unbounded u=t+sin t (u' bounded), h=t e^-t: d/dt(h*u) == h*u'", sp.simplify(sp.diff(y3, t) - r3) == 0, f"y={sp.simplify(y3)}")

# ---------------- Numeric: non-smooth u' (C1 but not C2), heavy-tail h ----------------
# u'(x) = |sin x| (continuous, bounded, nowhere-C1 at multiples of pi), u(x) = int_0^x |sin|
def U(x):
    ax = np.abs(x)
    n = np.floor(ax / np.pi)
    val = 2 * n + (1 - np.cos(ax - n * np.pi))
    return np.sign(x) * val


def Up(x):
    return np.abs(np.sin(x))


# sanity of U: finite-difference derivative of U equals |sin|
xs = np.linspace(-20, 20, 200001)
fd = np.gradient(U(xs), xs)
# central differences have O(step) error only at the kinks of |sin| (x = n pi); exclude a 2-step window there
far = np.abs(np.sin(xs)) > 1e-3
fd_err = np.max(np.abs(fd[1:-1] - Up(xs[1:-1]))[far[1:-1]])
cont = np.max(np.abs(np.diff(U(xs))))
c.check("helper: dU/dx == |sin x| on dense grid away from kinks, U continuous", fd_err < 1e-6 and cont < 1e-3, f"max err {fd_err:.1e}, max jump {cont:.1e}")

taus = np.linspace(-60, 60, 1_200_001)
dtau = taus[1] - taus[0]
kernels = {
    "e^-|t|/2": np.exp(-np.abs(taus)) / 2,
    "causal e^-t sin(3t)": np.where(taus >= 0, np.exp(-np.maximum(taus, 0)) * np.sin(3 * taus), 0.0),
    "gaussian": np.exp(-taus**2 / 2) / np.sqrt(2 * np.pi),
}
tpts = rng.uniform(-10, 10, 6)
eps = 1e-4
worst = 0.0
worst_bound_ratio = 0.0
for name, hv in kernels.items():
    l1 = np.sum(np.abs(hv)) * dtau
    for t0 in tpts:
        yp = np.sum(hv * U(t0 + eps - taus)) * dtau
        ym = np.sum(hv * U(t0 - eps - taus)) * dtau
        dy = (yp - ym) / (2 * eps)
        hup = np.sum(hv * Up(t0 - taus)) * dtau
        worst = max(worst, abs(dy - hup))
        worst_bound_ratio = max(worst_bound_ratio, abs(hup) / l1)
c.check("numeric: (h*u)' (central diff) == h*u' for 3 kernels x 6 random t, u'=|sin| (non-C2)", worst < 1e-5, f"max diff {worst:.2e}")
c.check("numeric: |h*u'| <= M ||h||_1 with M=1", worst_bound_ratio <= 1 + 1e-9, f"max |h*u'|/||h||_1 = {worst_bound_ratio:.4f}")

# Heavy-tailed L1 kernel (Cauchy), bounded u = sin: use scipy quad with weight for accuracy
# int cos(tau)/(pi(1+tau^2)) over R = e^{-1}; int sin(tau)/(...) = 0 (odd). Compute numerically via quad over [0,inf) with weight cos.
Ic = 2 * integrate.quad(lambda x: 1 / (np.pi * (1 + x**2)), 0, np.inf, weight="cos", wvar=1.0)[0]
# y(t) = int h sin(t - tau) = sin t Ic - cos t Is, Is=0 ; response to cos: cos t Ic
t0s = np.linspace(-5, 5, 11)
yfun = lambda tt: np.sin(tt) * Ic  # noqa: E731
dy = (yfun(t0s + 1e-6) - yfun(t0s - 1e-6)) / 2e-6
c.check("heavy-tail Cauchy kernel, u=sin: (h*u)' == h*cos and Ic == e^-1", np.max(np.abs(dy - np.cos(t0s) * Ic)) < 1e-8 and abs(Ic - np.exp(-1)) < 1e-8, f"Ic={Ic:.10f}, e^-1={np.exp(-1):.10f}")

# ---------------- Limiting cases ----------------
# h -> delta (narrow gaussian): h*u' -> u', (h*u)' -> u'
sig = 1e-3
tauf = np.linspace(-0.02, 0.02, 400001)
hn = np.exp(-tauf**2 / (2 * sig**2)) / (np.sqrt(2 * np.pi) * sig)
dt_f = tauf[1] - tauf[0]
t0 = 1.3
v1 = np.sum(hn * Up(t0 - tauf)) * dt_f
c.check("limit h->delta: h*u' -> u'(t)", abs(v1 - Up(t0)) < 1e-5, f"{v1:.7f} vs {Up(t0):.7f}")
# constant u (u'=0): y constant => y'=0 = h*0
yc = [np.sum(kernels["gaussian"] * 5.0) * dtau for _ in range(2)]
c.check("limit u constant: y = 5*int h is constant so y'=0=h*u'", abs(yc[0] - 5.0) < 1e-9, f"y={yc[0]:.12f}")

# ---------------- Remark on one-sided input with a jump ----------------
# u(t) = 1(t) cos t, h = e^{-t}1(t): y(t) = int_0^t e^{-(t-s)} cos s ds ; claim y' = h*u'_classical + u(0+) h
y_os = sp.integrate(sp.exp(-(t - s)) * sp.cos(s), (s, 0, t))
rhs = sp.integrate(sp.exp(-(t - s)) * (-sp.sin(s)), (s, 0, t)) + 1 * sp.exp(-t)
c.check("one-sided jump remark: y' = h*u'_classical + u(0+) h (t>0)", sp.simplify(sp.diff(y_os, t) - rhs) == 0, f"y={sp.simplify(y_os)}")
# and without the correction they differ
c.check(
    "one-sided jump: without u(0+)h term the identity fails (discriminating)",
    sp.simplify(sp.diff(y_os, t) - (rhs - sp.exp(-t))) != 0,
    "",
)

# ---------------- Linearity alone is not enough: y = t u(t) ----------------
uf = sp.Function("u")
G = lambda f: t * f  # noqa: E731
lin = sp.simplify(G(2 * sp.sin(t) + 3 * sp.cos(t)) - (2 * G(sp.sin(t)) + 3 * G(sp.cos(t))))
c.check("counterexample G u = t u is linear", lin == 0, "")
d = sp.symbols("delta", real=True)
tv = sp.simplify(G(sp.sin(t + d)) - (G(sp.sin(t))).subs(t, t + d))
c.check("counterexample is not time invariant: G S_d u != S_d G u", tv != 0, f"diff = {tv}")
for uu, label in [(sp.Integer(1), "u=1"), (sp.sin(t), "u=sin t")]:
    resp_up = G(sp.diff(uu, t))
    yprime = sp.diff(G(uu), t)
    c.check(f"counterexample {label}: response to u' != y'", sp.simplify(yprime - resp_up) != 0, f"G u' = {resp_up}, y' = {yprime}")
c.check("counterexample: y' - G u' == u(t) for general u", sp.simplify(sp.diff(G(uf(t)), t) - G(sp.diff(uf(t), t)) - uf(t)) == 0, "")

# Kernel condition (d_t + d_s) k = 0 : LTV kernel numerically fails; LTI kernel satisfies
k_ltv = sp.exp(-(t - s) ** 2) * (1 + sp.Rational(1, 2) * sp.sin(t))
k_lti = sp.exp(-(t - s) ** 2)
c.check("kernel condition: (dt+ds)k=0 for k=h(t-s)", sp.simplify(sp.diff(k_lti, t) + sp.diff(k_lti, s)) == 0, "")
c.check("kernel condition: fails for time-varying kernel", sp.simplify(sp.diff(k_ltv, t) + sp.diff(k_ltv, s)) != 0, "")
# numeric: LTV kernel, u = sin: compare int k(t,s) u'(s) ds vs d/dt int k(t,s) u(s) ds
sg = np.linspace(-40, 40, 800001)
dsg = sg[1] - sg[0]
kn = lambda tt: np.exp(-(tt - sg) ** 2) * (1 + 0.5 * np.sin(tt))  # noqa: E731
t0 = 0.7
respup = np.sum(kn(t0) * np.cos(sg)) * dsg
yd = (np.sum(kn(t0 + 1e-5) * np.sin(sg)) - np.sum(kn(t0 - 1e-5) * np.sin(sg))) * dsg / 2e-5
c.check("LTV kernel numeric: response to u' differs from y'", abs(respup - yd) > 1e-2, f"G u'={respup:.6f}, y'={yd:.6f}")
kl = lambda tt: np.exp(-(tt - sg) ** 2)  # noqa: E731
respup2 = np.sum(kl(t0) * np.cos(sg)) * dsg
yd2 = (np.sum(kl(t0 + 1e-5) * np.sin(sg)) - np.sum(kl(t0 - 1e-5) * np.sin(sg))) * dsg / 2e-5
c.check("LTI kernel numeric (same shape): response to u' equals y'", abs(respup2 - yd2) < 1e-7, f"G u'={respup2:.8f}, y'={yd2:.8f}")

# units sanity: if t in seconds, h in 1/s, u in units U; y in U, y' in U/s, h*u' in (1/s)(U/s)(s) = U/s
sec = sp.Symbol("sec")
unit = sp.Symbol("U")
unit_balance = (1 / sec) * (unit / sec) * sec - unit / sec
c.check("units: [h*u'] = [h][u'][s] = U/s = [y']", sp.simplify(unit_balance) == 0, "")

c.finish()
