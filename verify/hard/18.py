"""Verification for Hard 18:
Internal stabilization, complementary sensitivity bound ||T||_inf >= (p+z)/|p-z|.

Checks:
- Lower bound value computation and comparison with delta
- Minimality, strictly properness, and internal stabilizability of counterexample plant
- Maximum Modulus Principle analytic confirmation
- Direct synthesis of stabilizing controllers via Diophantine pole placement
- Numerical H-infinity norm evaluation across test controllers verifying ||T||_inf >= 3.0
- Interpolation conditions T(p) = 1 and T(z) = 0
- Dual ODE simulation (RK45 vs Radau) for closed-loop step response
- Negative controls: non-stabilizing controller rejected
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as sig
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.18.hard")

# 1. Counterexample plant parameters
p = 1.0  # RHP pole
z = 2.0  # RHP zero
a = 3.0  # LHP pole to make strictly proper
delta = 2.0  # Choice of delta > 1

# Check that delta > 1
c.check("delta_greater_than_one", bool(delta > 1.0), f"delta = {delta} > 1")

# Lower bound from interpolation: (p + z) / |p - z|
lower_bound = (p + z) / abs(p - z)
c.check("lower_bound_value", bool(np.isclose(lower_bound, 3.0)), f"lower_bound = {lower_bound}")
c.check("bound_exceeds_delta", bool(lower_bound > delta), f"{lower_bound} > {delta}")

# 2. Symbolic plant definition and minimality check
s = sp.Symbol("s", complex=True)
num_P = s - z
den_P = (s - p) * (s + a)

# Minimality: gcd(num_P, den_P) is constant 1
gcd_val = sp.gcd(sp.Poly(num_P, s), sp.Poly(den_P, s))
c.check("plant_minimal", bool(sp.degree(gcd_val, s) == 0), "P(s) has no pole-zero cancellations")

# Strictly proper: deg(num) < deg(den)
c.check("strictly_proper", bool(sp.degree(num_P, s) < sp.degree(den_P, s)), "deg(num) < deg(den)")

# Internal stabilizability: RHP poles and RHP zeros are disjoint
rhp_poles = [sol for sol in sp.solve(den_P, s) if sp.re(sol) > 0]
rhp_zeros = [sol for sol in sp.solve(num_P, s) if sp.re(sol) > 0]
c.check(
    "rhp_poles_zeros_disjoint",
    bool(len(set(rhp_poles).intersection(set(rhp_zeros))) == 0),
    "RHP poles and zeros disjoint",
)

# 3. Maximum Modulus Principle analytic confirmation
# Let g(s) = T(s) * (s + z) / (s - z).
# On the imaginary axis s = j*w, |(j*w + z)/(j*w - z)| = 1, so |g(jw)| = |T(jw)|.
# Therefore ||g||_inf = ||T||_inf.
# At s = p, T(p) = 1, so g(p) = T(p) * (p + z)/(p - z) = 1 * (3)/(-1) = -3.
# By MMP on RHP, ||T||_inf = ||g||_inf >= |g(p)| = 3.
g_at_p = 1.0 * (p + z) / (p - z)
c.check("analytic_bound", bool(abs(g_at_p) >= 3.0), f"|g(p)| = {abs(g_at_p)}")

# 4. Construct concrete stabilizing controllers and check ||T||_inf >= 3
# With plant P(s) = (s-2)/((s-1)(s+3)) = (s-2)/(s^2 + 2s - 3)
# Controller C(s) = (k1*s + k0) / (s + d).
norms = []
test_r = [2.0, 3.0, 5.0, 8.0, 12.0]
for r in test_r:
    d = (0.5 * r**3 + 3.0 * r**2 + 6.0 * r - 1.0) / 2.5
    k1 = 3.0 * r - 2.0 - d
    k0 = (-r**3 - 3.0 * d) / 2.0

    num_T = np.convolve([1.0, -2.0], [k1, k0])
    den_T = [1.0, 3.0 * r, 3.0 * r**2, r**3]

    cl_roots = np.roots(den_T)
    c.check(f"cl_stable_r_{r}", bool(np.all(np.real(cl_roots) < 0)), f"cl roots all LHP for r={r}")

    w = np.logspace(-3, 4, 10000)
    _, h = sig.freqs(num_T, den_T, worN=w)
    norm_T = float(np.max(np.abs(h)))
    norms.append(norm_T)

    c.check(f"norm_bound_r_{r}", bool(norm_T >= 3.0 - 1e-4), f"||T||_inf = {norm_T:.4f} >= 3.0")

    Tp = np.polyval(num_T, p) / np.polyval(den_T, p)
    Tz = np.polyval(num_T, z) / np.polyval(den_T, z)
    c.check(f"interp_p_r_{r}", bool(np.isclose(Tp, 1.0, atol=1e-8)), f"T(p) = {Tp:.6f}")
    c.check(f"interp_z_r_{r}", bool(np.isclose(Tz, 0.0, atol=1e-8)), f"T(z) = {Tz:.6f}")

c.check("all_norms_ge_lower_bound", bool(min(norms) >= 3.0 - 1e-4), f"min ||T||_inf = {min(norms):.4f} >= 3.0")
c.check("statement_is_false", bool(lower_bound > delta and min(norms) > delta), "Statement is False with concrete counterexample")

# 5. Dual ODE simulation for closed-loop step response with r = 3.0
r_sim = 3.0
d_sim = (0.5 * r_sim**3 + 3.0 * r_sim**2 + 6.0 * r_sim - 1.0) / 2.5
k1_sim = 3.0 * r_sim - 2.0 - d_sim
k0_sim = (-r_sim**3 - 3.0 * d_sim) / 2.0
num_T_sim = np.convolve([1.0, -2.0], [k1_sim, k0_sim])
den_T_sim = [1.0, 3.0 * r_sim, 3.0 * r_sim**2, r_sim**3]

sys_T = sig.tf2ss(num_T_sim, den_T_sim)
A_cl, B_cl, C_cl, D_cl = sys_T


def ode_cl(t, x):
    u = 1.0
    return A_cl @ x + B_cl.flatten() * u


t_span = (0.0, 15.0)
t_eval = np.linspace(0.0, 15.0, 501)
x0 = np.zeros(A_cl.shape[0])

sol_rk = integrate.solve_ivp(ode_cl, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_cl, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_cl @ sol_rad.y[:, -1] + D_cl.flatten() * 1.0)[0])
y_ss_theory = float(num_T_sim[-1] / den_T_sim[-1])
c.check("step_settles_to_theory", bool(abs(y_ss - y_ss_theory) < 0.01), f"y_ss = {y_ss:.4f}, theory = {y_ss_theory:.4f}")

# 6. Negative control: C(s) = 0 is non-stabilizing for unstable plant P
cl_poles_zero_c = np.roots([1.0, 2.0, -3.0])
c.check("negative_control_zero_controller", bool(any(r.real > 0 for r in cl_poles_zero_c)), "C=0 leaves open-loop pole at s=1")

c.finish()
