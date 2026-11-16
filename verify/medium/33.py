"""Verify 1.33.medium: u=1 on [0,1), u=0 on [1,3/2] drives the double integrator from 0 to (1,1) at T=3/2."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.33.medium")

A = np.array([[0.0, 1.0], [0.0, 0.0]])
B = np.array([[0.0], [1.0]])
target = np.array([1.0, 1.0])


def zoh_step(x, u, h):
    """Exact ZOH propagation via augmented matrix exponential (independent of hand integration)."""
    M = np.zeros((3, 3))
    M[:2, :2] = A * h
    M[:2, 2:] = B * h
    E = expm(M)
    return E[:2, :2] @ x + E[:2, 2] * u


def run_pieces(pieces):
    x = np.zeros(2)
    for u, h in pieces:
        x = zoh_step(x, u, h)
    return x


# 1. Exact symbolic integration of the ODE with the claimed piecewise control
t, s = sp.symbols("t s", real=True)
u_pw = sp.Piecewise((1, s < 1), (0, True))
x2_T = sp.integrate(u_pw, (s, 0, t))
x2_fun = sp.Lambda(t, x2_T)
x1_T = sp.integrate(x2_fun(s), (s, 0, sp.Rational(3, 2)))
x2_end = sp.simplify(x2_T.subs(t, sp.Rational(3, 2)))
c.check("sympy exact: x(3/2) == (1,1) for claimed control",
        sp.simplify(x1_T - 1) == 0 and sp.simplify(x2_end - 1) == 0,
        f"x1={x1_T}, x2={x2_end}")

# 2. Exact ZOH matrix-exponential propagation
xz = run_pieces([(1.0, 1.0), (0.0, 0.5)])
c.check("ZOH expm propagation reaches (1,1)", np.allclose(xz, target, atol=1e-12), f"x={xz}")

# 3. Intermediate state x(1) = (1/2, 1)
x_mid = run_pieces([(1.0, 1.0)])
c.check("intermediate x(1) = (1/2, 1)", np.allclose(x_mid, [0.5, 1.0], atol=1e-12), f"x(1)={x_mid}")

# 4. Numerical ODE integration (RK45, tight tolerances) of the actual switched system
def f(tt, x):
    u = 1.0 if tt < 1.0 else 0.0
    return [x[1], u]


sol = solve_ivp(f, [0, 1.5], [0.0, 0.0], rtol=1e-11, atol=1e-13, max_step=1e-3, dense_output=True)
xe = sol.y[:, -1]
c.check("solve_ivp reaches (1,1) at T=1.5", np.allclose(xe, target, atol=1e-6), f"x(T)={xe}")

# 5. Not reached before T: distance to target strictly positive on [0, 1.5-eps]
tt = np.linspace(0, 1.5, 200001)
xs = sol.sol(tt)
dist = np.hypot(xs[0] - 1, xs[1] - 1)
first_hit = tt[np.argmax(dist < 1e-6)]
c.check("first arrival at target is t=3/2 (dense grid 2e5 pts)",
        abs(first_hit - 1.5) < 1e-4 and dist[:-100].min() > 1e-5,
        f"first_hit={first_hit}, min dist before end={dist[:-100].min():.3e}")

# 6. Control is piecewise-constant with finitely many pieces and bounded
u_vals = np.array([1.0 if x < 1.0 else 0.0 for x in tt[::1000]])
c.check("control takes only values {0,1} (piecewise constant, 1 switch)",
        set(np.unique(u_vals)) <= {0.0, 1.0} and np.count_nonzero(np.diff(u_vals)) == 1,
        f"unique={np.unique(u_vals)}")

# 7. Alternative: u = 1/2 on [0,2] (limiting case h=1 of the family)
xa = run_pieces([(0.5, 2.0)])
c.check("alternative u=1/2 on [0,2] reaches (1,1)", np.allclose(xa, target, atol=1e-12), f"x={xa}")

# 8. Family symbolically: x(2h) via exact ZOH (sympy matrix exponential) with claimed u1,u2
h = sp.symbols("h", positive=True)
As = sp.Matrix([[0, 1], [0, 0]])
Bs = sp.Matrix([0, 1])
tau = sp.symbols("tau", positive=True)
Phi = (As * h).exp()
Gam = sp.integrate((As * tau).exp() * Bs, (tau, 0, h))
u1 = (2 - h) / (2 * h**2)
u2 = (3 * h - 2) / (2 * h**2)
xf = Phi * (Gam * u1) + Gam * u2
c.check("sympy: family formula reaches (1,1) for all h>0",
        sp.simplify(xf[0] - 1) == 0 and sp.simplify(xf[1] - 1) == 0, f"x(2h)={sp.simplify(xf.T)}")

# 9. Family uniqueness: solve the 2x2 linear system for u1,u2 independently
U1, U2 = sp.symbols("U1 U2")
xg = Phi * (Gam * U1) + Gam * U2
solu = sp.solve([xg[0] - 1, xg[1] - 1], [U1, U2], dict=True)
c.check("independent solve of 2-step equations gives the claimed u1,u2",
        len(solu) == 1 and sp.simplify(solu[0][U1] - u1) == 0 and sp.simplify(solu[0][U2] - u2) == 0,
        f"solve={solu}")

# 10. Random-h numeric test of the family (fixed seed, edge cases)
rng = np.random.default_rng(33)
hs = np.concatenate([[1e-3, 2 / 3, 1.0, 2.0, 50.0], rng.uniform(0.01, 10, 300)])
errs = []
for hv in hs:
    a = (2 - hv) / (2 * hv**2)
    b = (3 * hv - 2) / (2 * hv**2)
    errs.append(np.max(np.abs(run_pieces([(a, hv), (b, hv)]) - target)))
c.check("family reaches (1,1) for 305 values of h", max(errs) < 1e-6, f"max err={max(errs):.2e}")

# 11. Limiting case h=2/3 gives u2=0, h=1 gives u1=u2=1/2
c.check("special cases h=2/3 -> u2=0, h=1 -> u1=u2=1/2",
        u2.subs(h, sp.Rational(2, 3)) == 0 and u1.subs(h, 1) == sp.Rational(1, 2) and u2.subs(h, 1) == sp.Rational(1, 2),
        f"u2(2/3)={u2.subs(h, sp.Rational(2, 3))}, u1(1)={u1.subs(h, 1)}")

# 12. Controllability (target reachable at all)
Wc = np.hstack([B, A @ B])
c.check("system controllable (rank [B AB] = 2)", np.linalg.matrix_rank(Wc) == 2, f"rank={np.linalg.matrix_rank(Wc)}")

# 13. (1,1) is not an equilibrium: x1_dot = x2 = 1 for any u
xdot = A @ target
c.check("(1,1) not an equilibrium (x1dot = 1 != 0)", abs(xdot[0]) > 0.5, f"Ax={xdot}")

# 14. Negative control: perturbing the switching time breaks it (check is discriminating)
xp = run_pieces([(1.0, 1.05), (0.0, 0.45)])
c.check("perturbed switch time misses target (sanity)", np.linalg.norm(xp - target) > 1e-3, f"x={xp}")

# 15. Units: x1 [m], x2 [m/s], u [m/s^2]; x1(T) = u t1^2/2 + u t1 (T-t1): dimensional consistency
# check with scaled time: if time is scaled by k and u by 1/k^2, x1 is invariant but x2 scales by 1/k
k = 2.0
xk = run_pieces([(1.0 / k**2, k * 1.0), (0.0, k * 0.5)])
c.check("time-scaling sanity: x1 invariant, x2 scales 1/k", np.allclose(xk, [1.0, 1.0 / k], atol=1e-12), f"x={xk}")

c.finish()
