"""Verify 1.24.medium: for xdot=f(x), x~(tau)=x(tau+t0) solves dx~/dtau=f(x~), x~(0)=x0."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.24.medium")
rng = np.random.default_rng(2424)

t, tau, t0, x0 = sp.symbols("t tau t_0 x_0", real=True)

# ---------------------------------------------------------------------------
# 1. Exact symbolic: explicit solutions of autonomous ODEs, shifted
# ---------------------------------------------------------------------------
cases = []
# xdot = x^2 ; solution through (t0,x0): x0/(1 - x0 (t - t0))
f1 = lambda X: X**2  # noqa: E731
x1 = x0 / (1 - x0 * (t - t0))
cases.append(("x^2", f1, x1))
# xdot = -a x
a = sp.Symbol("a", positive=True)
f2 = lambda X: -a * X  # noqa: E731
x2 = x0 * sp.exp(-a * (t - t0))
cases.append(("-a x", f2, x2))
# logistic xdot = x(1-x)
f3 = lambda X: X * (1 - X)  # noqa: E731
x3 = x0 * sp.exp(t - t0) / (1 - x0 + x0 * sp.exp(t - t0))
cases.append(("x(1-x)", f3, x3))
# xdot = 1 + x^2 : x = tan(t - t0 + atan x0)
f4 = lambda X: 1 + X**2  # noqa: E731
x4 = sp.tan(t - t0 + sp.atan(x0))
cases.append(("1+x^2", f4, x4))

for name, f, xs in cases:
    # first confirm xs actually solves the ODE with x(t0)=x0 (so the test is meaningful)
    orig_ok = sp.simplify(sp.diff(xs, t) - f(xs)) == 0 and sp.simplify(xs.subs(t, t0) - x0) == 0
    xt = xs.subs(t, tau + t0)
    shifted_ode = sp.simplify(sp.diff(xt, tau) - f(xt))
    shifted_ic = sp.simplify(xt.subs(tau, 0) - x0)
    c.check(f"exact: f={name}: x~ satisfies dx~/dtau=f(x~), x~(0)=x0",
            orig_ok and shifted_ode == 0 and shifted_ic == 0,
            f"residual={shifted_ode}, ic={shifted_ic}")

# Generic symbolic chain rule with an undefined function
X = sp.Function("X")
xt_gen = X(tau + t0)
d = sp.diff(xt_gen, tau)
# substitute X'(s) = F(X(s)) by evaluating the derivative at s = tau+t0
sarg = sp.Symbol("s_")
dX = sp.diff(X(sarg), sarg).subs(sarg, tau + t0)
c.check("generic chain rule: d/dtau X(tau+t0) = X'(tau+t0)",
        sp.simplify(d - dX) == 0, f"d={d}")

# ---------------------------------------------------------------------------
# 2. Numerical: random nonlinear autonomous vector fields, 200 instances
# ---------------------------------------------------------------------------
def make_f(A, B, bvec):
    def f(_t, x):
        return A @ x + np.tanh(B @ x) + bvec - 0.1 * x * (x @ x)
    return f

max_dev = 0.0
fails = 0
for k in range(200):
    n = rng.integers(1, 5)
    A = rng.normal(size=(n, n))
    B = rng.normal(size=(n, n))
    bvec = rng.normal(size=n)
    f = make_f(A, B, bvec)
    t0v = rng.choice([0.0, rng.uniform(-50, 50), 1e3 * rng.uniform(-1, 1)])
    x0v = rng.normal(size=n) * rng.choice([0.01, 1.0, 3.0])
    Tlen = rng.uniform(0.1, 2.0)
    taus = np.linspace(0, Tlen, 21)
    # original solved from t0 on absolute time; shifted solved from 0
    so = solve_ivp(f, (t0v, t0v + Tlen), x0v, t_eval=t0v + taus, rtol=1e-11, atol=1e-12, method="DOP853")
    ss = solve_ivp(f, (0.0, Tlen), x0v, t_eval=taus, rtol=1e-11, atol=1e-12, method="DOP853")
    if not (so.success and ss.success):
        fails += 1
        continue
    dev = np.max(np.abs(so.y - ss.y)) / (1 + np.max(np.abs(ss.y)))
    max_dev = max(max_dev, dev)
c.check("200 random autonomous f: x(tau+t0) (from t0) == solution from 0 with x0",
        fails == 0 and max_dev < 1e-7, f"fails={fails}, max rel dev={max_dev:.2e}")

# Finite-difference derivative of shifted trajectory equals f(x~) on dense grid
f = make_f(np.array([[0.0, 1.0], [-1.0, -0.2]]), np.eye(2), np.zeros(2))
t0v = 7.3
x0v = np.array([1.0, -0.5])
sol = solve_ivp(f, (t0v, t0v + 3.0), x0v, dense_output=True, rtol=1e-12, atol=1e-13, method="DOP853")
taus = np.linspace(0.01, 2.99, 100001)
h = 1e-5
xt = lambda s: sol.sol(s + t0v)  # noqa: E731
deriv = (xt(taus + h) - xt(taus - h)) / (2 * h)
fx = np.array([f(0, xt(s)) for s in taus[::100]]).T
res = np.max(np.abs(deriv[:, ::100] - fx))
c.check("dense grid (1e5 pts): finite-diff dx~/dtau equals f(x~(tau))", res < 1e-6, f"max residual={res:.2e}")
c.check("x~(0) = x0", np.max(np.abs(xt(0.0) - x0v)) < 1e-12, "")

# ---------------------------------------------------------------------------
# 3. Sensitivity / remark: non-autonomous f(x,t) -> shifted solves f(x~, tau+t0), not f(x~, tau)
# ---------------------------------------------------------------------------
g = lambda tt, x: np.array([-x[0] + np.sin(tt)])  # noqa: E731
t0v = 1.7
x0v = np.array([0.3])
so = solve_ivp(g, (t0v, t0v + 3), x0v, t_eval=t0v + np.linspace(0, 3, 31), rtol=1e-11, atol=1e-12)
ss_wrong = solve_ivp(g, (0, 3), x0v, t_eval=np.linspace(0, 3, 31), rtol=1e-11, atol=1e-12)
ss_right = solve_ivp(lambda tt, x: g(tt + t0v, x), (0, 3), x0v, t_eval=np.linspace(0, 3, 31),
                     rtol=1e-11, atol=1e-12)
dev_wrong = np.max(np.abs(so.y - ss_wrong.y))
dev_right = np.max(np.abs(so.y - ss_right.y))
c.check("non-autonomous: shift fails for f(x,tau) (test is sensitive) but holds for f(x,tau+t0)",
        dev_wrong > 1e-2 and dev_right < 1e-8, f"dev_wrong={dev_wrong:.2e}, dev_right={dev_right:.2e}")

# ---------------------------------------------------------------------------
# 4. Limiting / special cases
# ---------------------------------------------------------------------------
# t0 = 0: shift is identity
c.check("t0=0: x~ == x", sp.simplify(x1.subs(t0, 0).subs(t, tau) - x1.subs(t, tau + t0).subs(t0, 0)) == 0, "")
# equilibrium: f(x0)=0 -> constant solution, shift constant
xe = sp.Integer(1)
c.check("equilibrium x0=1 of x(1-x): constant solution shifts to constant",
        sp.simplify(x3.subs(x0, 1)) == 1 and f3(xe) == 0, "")
# Domain shift: x' = x^2, x0=1, t0=2 blows up at t=3 -> x~ blows up at tau=1 (J~ = J - t0)
bt = sp.solve(sp.Eq(1 - x0 * (t - t0), 0), t)[0].subs({x0: 1, t0: 2})
btau = sp.solve(sp.Eq(1 - 1 * tau, 0), tau)[0]
c.check("interval shifts: escape time t=3 maps to tau=1 = 3 - t0", bt == 3 and btau == bt - 2, f"t*={bt}, tau*={btau}")
# Uniqueness remark with non-Lipschitz f = sqrt|x|: non-unique solutions but each shifted still solves
xs_nu = sp.Piecewise((0, t <= 1), ((t - 1) ** 2 / 4, True))
fnu = lambda Xv: sp.sqrt(sp.Abs(Xv))  # noqa: E731
tt_s = np.linspace(-2, 4, 601)
xn = sp.lambdify(t, xs_nu.subs(t, t + 3), "numpy")  # shift by t0=3 (x(3)=1)
dxn = sp.lambdify(t, sp.diff(xs_nu, t).subs(t, t + 3), "numpy")
resid = np.max(np.abs(np.array([dxn(v) for v in tt_s]) - np.sqrt(np.abs(np.array([xn(v) for v in tt_s])))))
c.check("non-Lipschitz sqrt|x|: shifted solution still satisfies ODE (uniqueness not needed)",
        resid < 1e-12 and abs(xn(0.0) - 1.0) < 1e-12, f"resid={resid:.2e}")

# Units: tau has units of time; derivative wrt tau == derivative wrt t because dt/dtau = 1
c.check("units: dt/dtau = 1 (same time units)", sp.diff(tau + t0, tau) == 1, "")

c.finish()
