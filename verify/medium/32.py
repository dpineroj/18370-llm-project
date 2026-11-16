"""Verify 1.32.medium: unique real equilibrium x_e=1 (u_e=0); linearization dz/dt = -3 z + v (A=-3, B=1), locally asymptotically stable."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.32.medium")

x, u, z, v = sp.symbols("x u z v")
f = 1 - x**3 + u

A_claim, B_claim, xe_claim = -3, 1, 1

# ---- 1. Equilibria: exact real roots of f(x,0)=0, independent of the claimed cube-root argument
real_roots = sp.real_roots(sp.Poly(f.subs(u, 0), x))
c.check("exactly one real equilibrium of 1 - x^3 = 0 (sympy real_roots)",
        len(set(real_roots)) == 1, f"real roots = {real_roots}")
c.check("that real equilibrium equals claimed x_e = 1 exactly",
        len(real_roots) >= 1 and sp.simplify(real_roots[0] - xe_claim) == 0, f"{real_roots}")
all_roots = sp.solve(f.subs(u, 0), x)
nonreal = [r for r in all_roots if not r.is_real]
c.check("other two roots are the non-real pair -1/2 +- i*sqrt(3)/2",
        len(nonreal) == 2 and all(sp.simplify(sp.re(r) + sp.Rational(1, 2)) == 0 and
                                  sp.simplify(sp.Abs(sp.im(r)) - sp.sqrt(3) / 2) == 0 for r in nonreal),
        f"{all_roots}")

# Brute-force sign sweep on a dense grid (no polynomial theory): count sign changes of f(x,0)
xs = np.linspace(-50, 50, 2_000_001)
fx = 1 - xs**3
sg = np.sign(fx)
nz = sg != 0  # a grid point may land exactly on a root (sign 0); drop it and count sign flips
sign_changes = np.where(np.diff(sg[nz]) != 0)[0]
xs_nz = xs[nz]
c.check("dense grid sweep (2e6 pts on [-50,50]) finds exactly one zero crossing, near x=1",
        len(sign_changes) == 1 and abs(xs_nz[sign_changes[0]] - 1) < 1e-3,
        f"crossings between {[(xs_nz[i], xs_nz[i + 1]) for i in sign_changes]}")
# Strict monotonicity of f in x (f_x = -3x^2 <= 0, zero only at x=0) => at most one real root; check exactly
c.check("f(x,0) strictly decreasing => at most one real root (sympy: f'(x) <= 0 with equality only at 0)",
        sp.solve(sp.diff(f, x) > 0, x) == False,  # noqa: E712
        f"solve(-3x^2>0) -> {sp.solve(sp.diff(f, x) > 0, x)}")

# ---- 2. Taylor expansion (exact substitution, independent of the Jacobian)
dz = sp.expand(f.subs({x: xe_claim + z, u: v}))
c.check("exact expansion 1-(1+z)^3+v equals -3z-3z^2-z^3+v",
        sp.expand(dz - (-3 * z - 3 * z**2 - z**3 + v)) == 0, f"{dz}")
c.check("constant term of expansion is 0 (confirms (1,0) is an equilibrium)",
        dz.subs({z: 0, v: 0}) == 0, f"{dz.subs({z: 0, v: 0})}")
lin_z = sp.Poly(dz, z, v).coeff_monomial(z)
lin_v = sp.Poly(dz, z, v).coeff_monomial(v)
c.check("Taylor first-order coefficient of z equals claimed A=-3", lin_z == A_claim, f"{lin_z}")
c.check("Taylor first-order coefficient of v equals claimed B=1", lin_v == B_claim, f"{lin_v}")

# ---- 3. Jacobian, symbolically and by numerical finite differences (different method)
A_jac = sp.diff(f, x).subs({x: xe_claim, u: 0})
B_jac = sp.diff(f, u).subs({x: xe_claim, u: 0})
c.check("symbolic Jacobian A = df/dx|(1,0) matches claim", A_jac == A_claim, f"{A_jac}")
c.check("symbolic Jacobian B = df/du|(1,0) matches claim", B_jac == B_claim, f"{B_jac}")
fn = sp.lambdify((x, u), f, "numpy")
h = 1e-6
A_fd = (fn(1 + h, 0) - fn(1 - h, 0)) / (2 * h)
B_fd = (fn(1, h) - fn(1, -h)) / (2 * h)
c.check("central finite-difference A matches -3 (tol 1e-6)", abs(A_fd - A_claim) < 1e-6, f"A_fd={A_fd}")
c.check("central finite-difference B matches 1 (tol 1e-6)", abs(B_fd - B_claim) < 1e-6, f"B_fd={B_fd}")

# ---- 4. Time simulation: nonlinear vs linear for small perturbations, error should be O(eps^2)
rng = np.random.default_rng(32)
t_end = 5.0
tt = np.linspace(0, t_end, 2001)
worst_ratio = 0.0
for eps in [1e-2, 1e-3]:
    errs = []
    for _ in range(20):
        z0 = eps * rng.uniform(-1, 1)
        w = rng.uniform(0.2, 5.0)
        vamp = eps * rng.uniform(-1, 1)
        vfun = lambda t, w=w, vamp=vamp: vamp * np.sin(w * t)  # noqa: E731
        nl = solve_ivp(lambda t, X: [1 - X[0]**3 + vfun(t)], (0, t_end), [1 + z0], t_eval=tt,
                       rtol=1e-11, atol=1e-14)
        li = solve_ivp(lambda t, Z: [A_claim * Z[0] + B_claim * vfun(t)], (0, t_end), [z0], t_eval=tt,
                       rtol=1e-11, atol=1e-14)
        errs.append(np.max(np.abs((nl.y[0] - 1) - li.y[0])))
    worst_ratio = max(worst_ratio, max(errs) / eps**2)
c.check("nonlinear vs linearized simulation error scales as O(eps^2) (max err/eps^2 < 5)",
        worst_ratio < 5, f"max err/eps^2 = {worst_ratio:.3f}")

# A wrong A (e.g. -1 or +3) would give O(eps) error; confirm the test discriminates
z0 = 1e-3
nl = solve_ivp(lambda t, X: [1 - X[0]**3], (0, 2), [1 + z0], t_eval=tt[:801], rtol=1e-12, atol=1e-15)
fit_rate = -np.polyfit(tt[:801], np.log(np.abs(nl.y[0] - 1)), 1)[0]
c.check("simulated decay rate of small perturbation ~3 (=> A=-3, stable)", abs(fit_rate - 3) < 0.01,
        f"fitted rate = {fit_rate:.5f}")

# ---- 5. Limiting / special cases
# (a) eps -> 0: Taylor remainder / z -> 0
rem = sp.limit((dz - (A_claim * z + B_claim * v)) / z, z, 0)
c.check("limit z->0 of (exact - linear)/z = 0 (linearization is first-order exact)",
        sp.simplify(rem.subs(v, 0)) == 0, f"{rem}")
# (b) Large-signal: trajectories from far away still converge to x=1 (global uniqueness & stability)
finals = []
for x0 in [-3.0, -1.0, 0.0, 0.5, 2.0, 10.0]:
    s = solve_ivp(lambda t, X: [1 - X[0]**3], (0, 50), [x0], rtol=1e-10, atol=1e-12, method="LSODA")
    finals.append(s.y[0, -1])
c.check("trajectories from x0 in {-3,-1,0,0.5,2,10} all converge to 1 (no other real equilibrium)",
        np.allclose(finals, 1, atol=1e-6), f"finals={np.round(finals, 8)}")
# (c) Forced equilibrium with constant u: x_e = (1+u)^(1/3), d x_e/du = B/(-A) = 1/3 at u=0
ur = sp.symbols("ur", real=True)
xe_u = (1 + ur) ** sp.Rational(1, 3)  # real for ur > -1
c.check("explicit forced equilibrium (1+u)^(1/3) satisfies f=0", sp.simplify(f.subs({x: xe_u, u: ur})) == 0, "")
dxe = sp.simplify(sp.diff(xe_u, ur).subs(ur, 0))
c.check("implicit-function check: d x_e/du at u=0 equals -B/A = 1/3", sp.simplify(dxe - sp.Rational(-B_claim, A_claim)) == 0,
        f"dxe/du = {dxe}")

# ---- 6. Units sanity: A has units 1/time, so time constant 1/|A| = 1/3; check e-folding time in sim
idx = np.argmin(np.abs(np.abs(nl.y[0] - 1) - z0 * np.exp(-1)))
c.check("e-folding time of perturbation ~ 1/|A| = 1/3 (units of time)", abs(tt[idx] - 1 / 3) < 0.01,
        f"t_e = {tt[idx]:.4f}")

c.finish()
