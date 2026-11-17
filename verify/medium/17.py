"""Verify 1.17.medium: with I/PID control, e->e_inf, de/dt->0 and u->u_inf finite force e_inf=0;
finite lim y alone is insufficient (P=s/(s+1), u=k_i int e gives e->r/(1+k_i), u ramps)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.17.medium")
rng = np.random.default_rng(1717)

# ---------------------------------------------------------------------------
# Part A: the counterexample P(s)=s/(s+1), C(s)=k_i/s, exact (Laplace, independent of the ODE)
# ---------------------------------------------------------------------------
s, t = sp.symbols("s t", positive=True)
ki, r = sp.symbols("k_i r", positive=True)
P = s / (s + 1)
C = ki / s
R = r / s
Y = sp.simplify(P * C / (1 + P * C) * R)
E = sp.simplify(R / (1 + P * C))
U = sp.simplify(C / (1 + P * C) * R)

y_claim = ki * r / (1 + ki) * (1 - sp.exp(-(1 + ki) * t))
e_claim = r / (1 + ki) + ki * r / (1 + ki) * sp.exp(-(1 + ki) * t)
u_claim = ki * r / (1 + ki) * t + ki**2 * r / (1 + ki) ** 2 * (1 - sp.exp(-(1 + ki) * t))

# Compare Laplace transforms of the claimed time functions to the closed-loop transforms.
Ly = sp.laplace_transform(y_claim, t, s, noconds=True)
Le = sp.laplace_transform(e_claim, t, s, noconds=True)
Lu = sp.laplace_transform(u_claim, t, s, noconds=True)
c.check("claimed y(t) has Laplace transform PC/(1+PC)*r/s exactly",
        sp.simplify(Ly - Y) == 0, f"diff={sp.simplify(Ly - Y)}")
c.check("claimed e(t) has Laplace transform r/s/(1+PC) exactly",
        sp.simplify(Le - E) == 0, f"diff={sp.simplify(Le - E)}")
c.check("claimed u(t) has Laplace transform C/(1+PC)*r/s exactly",
        sp.simplify(Lu - U) == 0, f"diff={sp.simplify(Lu - U)}")

# Closed loop Y/R = k_i/(s+1+k_i)
T = sp.simplify(P * C / (1 + P * C))
c.check("closed loop T(s) = k_i/(s+1+k_i)", sp.simplify(T - ki / (s + 1 + ki)) == 0, f"T={T}")

# Realization check: xdot=-x+u, y=u-x gives Y/U = s/(s+1)
Xs = sp.Symbol("Xs")
Us = sp.Symbol("Us")
Xsol = sp.solve(sp.Eq(s * Xs, -Xs + Us), Xs)[0]
c.check("realization xdot=-x+u, y=u-x has transfer function s/(s+1)",
        sp.simplify((Us - Xsol) / Us - P) == 0, f"Y/U={sp.simplify((Us - Xsol) / Us)}")

# Final value theorem (independent) for e and y
e_fvt = sp.limit(s * E, s, 0)
y_fvt = sp.limit(s * Y, s, 0)
c.check("FVT: e_inf = r/(1+k_i) (nonzero for r != 0)",
        sp.simplify(e_fvt - r / (1 + ki)) == 0 and sp.simplify(e_fvt) != 0, f"e_inf={e_fvt}")
c.check("FVT: y_inf = k_i r/(1+k_i) finite",
        sp.simplify(y_fvt - ki * r / (1 + ki)) == 0, f"y_inf={y_fvt}")
# u diverges: u/t -> k_i r/(1+k_i) > 0
slope = sp.limit(u_claim / t, t, sp.oo)
c.check("u(t)/t -> k_i r/(1+k_i) > 0 (u ramps, has no finite limit)",
        sp.simplify(slope - ki * r / (1 + ki)) == 0 and sp.limit(u_claim, t, sp.oo) == sp.oo,
        f"slope={slope}")
# de/dt -> 0
c.check("de/dt -> 0 in the counterexample", sp.limit(sp.diff(e_claim, t), t, sp.oo) == 0, "")
c.check("initial conditions y(0)=0, u(0)=0", y_claim.subs(t, 0) == 0 and u_claim.subs(t, 0) == 0, "")

# Numerical time simulation (different method) of the state-space loop, several k_i, r
max_err = 0.0
for kv, rv in [(0.5, 1.0), (2.0, -3.0), (10.0, 0.7), (0.05, 2.0)]:
    def rhs(_t, z, kv=kv, rv=rv):
        x, u = z
        y = u - x
        return [-x + u, kv * (rv - y)]
    tt = np.linspace(0, 20, 2001)
    sol = solve_ivp(rhs, (0, 20), [0.0, 0.0], t_eval=tt, rtol=1e-11, atol=1e-12)
    x, u = sol.y
    y = u - x
    yf = sp.lambdify(t, y_claim.subs({ki: kv, r: sp.Symbol("rr")}).subs(sp.Symbol("rr"), rv), "numpy")
    uf = sp.lambdify(t, u_claim.subs({ki: kv, r: sp.Symbol("rr")}).subs(sp.Symbol("rr"), rv), "numpy")
    max_err = max(max_err, np.max(np.abs(y - yf(tt))), np.max(np.abs(u - uf(tt))))
    # end-of-horizon error vs claim
c.check("ODE simulation matches claimed y(t), u(t) (incl. negative r)", max_err < 1e-7, f"max err={max_err:.2e}")

# Limiting cases
c.check("limit k_i->0: e_inf -> r (no control)", sp.limit(e_fvt, ki, 0) == r, "")
c.check("limit k_i->oo: e_inf -> 0", sp.limit(e_fvt, ki, sp.oo) == 0, "")

# Units: e_inf/r and y_inf/r dimensionless and sum to 1
c.check("units/consistency: (y_inf + e_inf)/r = 1", sp.simplify((y_fvt + e_fvt) / r) == 1, "")

# ---------------------------------------------------------------------------
# Part B: positive statement. Random stable loops with I or PID control.
# When u converges (finite), e must -> 0. Also check I(t) -> (u_inf - k_p e_inf)/k_i.
# Also: whenever simulation shows e_inf != 0 with y converging, u must diverge.
# ---------------------------------------------------------------------------
from scipy.linalg import expm  # noqa: E402


def simulate_pid(A, B, Cc, kp, kiv, kd, rv, Tend=120.0, N=3001):
    """Plant xdot=Ax+Bu, y=Cc x (strictly proper, Cc B = 0 if kd != 0).
    u = kp e + ki z + kd edot, z' = e, e = r - y, edot = -Cc A x - Cc B u (Cc B = 0 => -Cc A x).
    Exact discretization of the augmented linear system; returns t, e, u, z, edot."""
    n = A.shape[0]
    Kx = -kp * Cc - kd * (Cc @ A)  # u = Kx x + ki z + kp r
    M = np.zeros((n + 2, n + 2))
    M[:n, :n] = A + B @ Kx
    M[:n, n] = B[:, 0] * kiv
    M[:n, n + 1] = B[:, 0] * kp * rv
    M[n, :n] = -Cc[0]
    M[n, n + 1] = rv
    maxre = np.max(np.linalg.eigvals(M[: n + 1, : n + 1]).real)
    if maxre > -0.15:
        return None, None, None, None, None, maxre
    tt = np.linspace(0, Tend, N)
    Phi = expm(M * (tt[1] - tt[0]))
    w = np.zeros(n + 2)
    w[n + 1] = 1.0
    W = np.empty((N, n + 2))
    for k in range(N):
        W[k] = w
        w = Phi @ w
    x = W[:, :n]
    z = W[:, n]
    e = rv - x @ Cc[0]
    edot = -(x @ (Cc @ A)[0])
    u = x @ Kx[0] + kiv * z + kp * rv
    return tt, e, u, z, edot, maxre


n_tested = 0
n_ok = 0
worst = 0.0
worst_I = 0.0
tries = 0
while n_tested < 120 and tries < 5000:
    tries += 1
    p1, p2 = -rng.uniform(0.3, 3.0, 2)
    K = rng.choice([-1, 1]) * rng.uniform(0.3, 3.0)
    A = np.array([[0.0, 1.0], [-p1 * p2, p1 + p2]])
    B = np.array([[0.0], [1.0]])
    Cc = np.array([[K, 0.0]])  # P = K/((s-p1)(s-p2)), relative degree 2 so PID is fine
    kp = rng.uniform(-1, 3) if rng.random() < 0.7 else 0.0
    kd = rng.uniform(0, 2) if rng.random() < 0.5 else 0.0
    kiv = rng.uniform(-2, 2)
    if abs(kiv) < 0.05:
        continue
    rv = rng.uniform(-2, 2)
    tt, e, u, z, edot, maxre = simulate_pid(A, B, Cc, kp, kiv, kd, rv)
    if maxre > -0.15:
        continue
    n_tested += 1
    I = np.concatenate([[0.0], np.cumsum(0.5 * (e[1:] + e[:-1]) * np.diff(tt))])  # independent quadrature
    if abs(u[-1] - u[-125]) < 1e-6 and abs(edot[-1]) < 1e-6:
        n_ok += 1
        worst = max(worst, abs(e[-1]))
        worst_I = max(worst_I, abs(I[-1] - (u[-1] - kp * e[-1] - kd * edot[-1]) / kiv))
c.check("120 random stable I/PI/PID loops: u, de/dt converge => |e_inf| ~ 0",
        n_tested == 120 and n_ok == n_tested and worst < 1e-6,
        f"tested={n_tested}, u-converged={n_ok}, max|e_end|={worst:.2e}")
c.check("random loops: trapezoid integral of e converges to (u_inf - k_p e_inf - k_d*0)/k_i",
        worst_I < 1e-3, f"max mismatch={worst_I:.2e}")

# Contrast: same machinery on the zero-at-0 plant s/(s+1) (y = u - x has feedthrough, done by hand):
# u must diverge while e_inf != 0 -- confirms the convergence test above is not vacuous.
kv, rv = 1.0, 1.0
M = np.array([[-1.0, 1.0, 0.0], [kv, -kv, kv * rv], [0.0, 0.0, 0.0]])  # states x, u, const
tt = np.linspace(0, 120, 12001)
Phi = expm(M * (tt[1] - tt[0]))
w = np.array([0.0, 0.0, 1.0])
xs = []
for _ in tt:
    xs.append(w)
    w = Phi @ w
xs = np.array(xs)
u_c = xs[:, 1]
e_c = rv - (xs[:, 1] - xs[:, 0])
c.check("contrast (P=s/(s+1)): u not converged and e_end ~ r/(1+k_i) = 0.5",
        abs(u_c[-1] - u_c[-500]) > 1e-2 and abs(e_c[-1] - 0.5) < 1e-9,
        f"u drift={u_c[-1] - u_c[-500]:.3f}, e_end={e_c[-1]:.9f}")

# Lemma sanity: a function with I' -> L != 0 cannot converge -- contrapositive example
# I(t) = L t + sin(t)/(1+t): I' -> L, |I| -> oo; and I(t)=sin(t^2)/t: I converges but I' has no limit
tsym = sp.Symbol("tau", positive=True)
Lv = sp.Rational(1, 3)
Ifun = Lv * tsym + sp.sin(tsym) / (1 + tsym)
c.check("lemma contrapositive: I'->1/3 implies I->oo",
        sp.limit(sp.diff(Ifun, tsym), tsym, sp.oo) == Lv and sp.limit(Ifun, tsym, sp.oo) == sp.oo, "")

# Insufficiency is genuine: in the counterexample the stated weaker hypothesis set
# (e finite limit, de/dt->0, y finite limit) holds while e_inf != 0, for sampled k_i>0.
viol = 0
for kv in rng.uniform(0.01, 50, 200):
    einf = float(e_fvt.subs({ki: kv, r: 1}))
    yinf = float(y_fvt.subs({ki: kv, r: 1}))
    if not (np.isfinite(yinf) and abs(einf) > 1e-6):
        viol += 1
c.check("200 random k_i>0: y_inf finite but e_inf != 0", viol == 0, f"violations={viol}")

c.finish()
