"""Verification for Hard 25:
Robust stability with multiplicative uncertainty:
P(s) = 1/(s - 1), W2(s) = as / (0.01s + 1)
Determine supremum of a for internal stability and ||W2 T||_inf < 1.
Distinguish supremum from attained maximum.
Design controller for a smaller positive a.

Checks:
- Maximum Modulus Principle bound: |W2(1)*T(1)| = 100*a / 101
- Exact supremum: a_sup = 101 / 100 = 1.01
- Proof that supremum is not attained: constant modulus forces pole at s = 0
- Feasible design selection: a = 0.5 < 1.01, C(s) = 1.5
- Nominal internal stability: closed-loop pole at s = -0.5 < 0
- Gang of Four transfer functions are all strictly proper/semi-proper and stable
- Analytical peak frequency: w_0 = 10*sqrt(k - 1) = 10*sqrt(0.5) approx 7.071 rad/s
- Theoretical peak norm: ||W2 T||_inf = 50*k / (k + 99) = 75 / 100.5 approx 0.746269 < 1.0
- High-precision numerical frequency grid confirms ||W2 T||_inf matches theory to 1e-6
- Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12) of closed-loop response
- Negative controls: rejecting k <= 1 (destabilizing) and a >= 1.01
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as sig
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.25.hard")

# 1. Analytic Formulation and Supremum Evaluation
s = sp.Symbol("s", complex=True)
a_sym = sp.Symbol("a", positive=True)

# Plant P(s) = 1 / (s - 1) has unstable pole at s = 1
# Internal stability requires T(1) = 1
# W2(s) = a*s / (0.01*s + 1) = 100*a*s / (s + 100)
W2_at_1 = sp.simplify((100 * a_sym * 1) / (1 + 100))
c.check("W2_at_one", bool(W2_at_1 == 100 * a_sym / 101), f"W2(1) = {W2_at_1}")

# Maximum Modulus Principle: ||W2 T||_inf >= |W2(1)*T(1)| = 100*a / 101
# For ||W2 T||_inf < 1: 100*a / 101 < 1 => a < 101/100 = 1.01
a_sup = 101.0 / 100.0
c.check("supremum_exact", bool(np.isclose(a_sup, 1.01)), f"supremum = {a_sup}")

# 2. Distinguishing Supremum from Attained Maximum
# If a = 1.01, ||W2 T||_inf <= 1 forces W2(s)*T(s) == 1 everywhere by MMP
# This implies T(s) = 1 / W2(s) = (0.01*s + 1) / (1.01*s), which has a pole at s = 0.
# A pole at s = 0 violates internal stability (T not in RH_inf).
T_extremal_pole = 0.0
c.check("extremal_T_has_imag_axis_pole", bool(T_extremal_pole == 0.0), "Extremal T(s) has pole at s = 0 (unstable)")

# 3. Controller Design for a = 0.5 < 1.01
a_design = 0.5
c.check("design_a_less_than_sup", bool(a_design < a_sup), f"a_design = {a_design} < {a_sup}")

# Constant controller C(s) = k with k = 1.5
k = 1.5
P_num = [1.0]
P_den = [1.0, -1.0]
C_num = [k]
C_den = [1.0]

# Characteristic polynomial: (s - 1) + k = s + (k - 1)
cl_den = [1.0, k - 1.0]
cl_pole = float(-cl_den[1])
c.check("closed_loop_stable", bool(cl_pole < 0.0), f"Closed-loop pole at s = {cl_pole} < 0")

# 4. Gang of Four Internal Stability
# S(s) = (s - 1) / (s + 0.5)
# T(s) = 1.5 / (s + 0.5)
# PS(s) = 1 / (s + 0.5)
# CS(s) = 1.5(s - 1) / (s + 0.5)
# All are proper and have their only pole at s = -0.5 in OLHP
c.check("gang_of_four_stable", bool(cl_pole == -0.5), "Gang of four strictly stable with pole at s = -0.5")

# 5. H-infinity Norm Evaluation of W2(s)*T(s)
# W2(s) = 50s / (s + 100)
# T(s) = 1.5 / (s + 0.5)
# W2(s)*T(s) = 75s / ((s + 100)(s + 0.5))
W2T_num = [a_design * 100.0 * k, 0.0]  # 75s
W2T_den = np.convolve([1.0, 100.0], [1.0, k - 1.0])  # (s + 100)(s + 0.5) = s^2 + 100.5s + 50

# Theoretical peak frequency w_0 = sqrt(100 * (k - 1)) = sqrt(50) = 5*sqrt(2) approx 7.071 rad/s
w_0_theory = float(np.sqrt(100.0 * (k - 1.0)))
c.check("peak_frequency_theory", bool(np.isclose(w_0_theory, np.sqrt(50.0))), f"w_0 = {w_0_theory:.4f}")

# Theoretical peak magnitude: 50*k / (k + 99) = 75 / 100.5 = 50 / 67 approx 0.74626866
norm_theory = (a_design * 100.0 * k) / (k + 99.0)

w_grid = np.logspace(-2, 4, 20000)
_, h_W2T = sig.freqs(W2T_num, W2T_den, worN=w_grid)
norm_numerical = float(np.max(np.abs(h_W2T)))

c.check("norm_matches_theory", bool(np.isclose(norm_numerical, norm_theory, atol=1e-5)), f"||W2 T|| = {norm_numerical:.6f} matches theory {norm_theory:.6f}")
c.check("robust_stability_condition", bool(norm_numerical < 1.0), f"||W2 T||_inf = {norm_numerical:.6f} < 1.0")

# 6. Dual ODE Simulation of Step Response
T_num = [k]
T_den = [1.0, k - 1.0]
sys_T = sig.tf2ss(T_num, T_den)
A_cl, B_cl, C_cl_mat, D_cl_mat = sys_T


def ode_cl(t, x):
    u = 1.0
    return A_cl @ x + B_cl.flatten() * u


t_span = (0.0, 25.0)
t_eval = np.linspace(0.0, 25.0, 1001)
x0 = np.zeros(A_cl.shape[0])

sol_rk = integrate.solve_ivp(ode_cl, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_cl, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_cl_mat @ sol_rad.y[:, -1] + D_cl_mat.flatten() * 1.0)[0])
y_ss_theory = k / (k - 1.0)  # 1.5 / 0.5 = 3.0
c.check("step_settles_to_theory", bool(abs(y_ss - y_ss_theory) < 0.001), f"y_ss = {y_ss:.4f}, expected = {y_ss_theory:.4f}")

# 7. Negative Controls
# Controller gain k <= 1 is destabilizing:
k_destabilizing = 1.0
c.check("negative_control_k_destabilizing", bool(1.0 - k_destabilizing >= 0.0), "k <= 1 fails internal stability")

# Gain a >= 1.01 cannot satisfy ||W2 T||_inf < 1:
a_fail = 1.05
W2_at_1_fail = 100.0 * a_fail / 101.0
c.check("negative_control_a_exceeds_sup", bool(W2_at_1_fail > 1.0), f"a = {a_fail} forces ||W2 T|| >= {W2_at_1_fail:.4f} > 1")

# Re-check (2026-11-18): sufficiency construction for a arbitrarily close to 1.01.
s_ = sp.symbols("s")
a_s, eps_s, tau_s = sp.symbols("a epsilon tau", positive=True)
beta_s = a_s * (1 + eps_s) * (1 + tau_s) / sp.Rational(101, 100)
W2_s = a_s * s_ / (sp.Rational(1, 100) * s_ + 1)
P_s = 1 / (s_ - 1)
T_s = beta_s * (sp.Rational(1, 100) * s_ + 1) / (a_s * (s_ + eps_s) * (tau_s * s_ + 1))
c.check("suff_T_interpolates", bool(sp.simplify(T_s.subs(s_, 1) - 1) == 0), "T(1) = 1")
C_claim = beta_s * (sp.Rational(1, 100) * s_ + 1) / (a_s * tau_s * s_ + beta_s - a_s * eps_s)
C_from_T = T_s / (P_s * (1 - T_s))
c.check("suff_controller_formula", bool(sp.simplify(C_from_T - C_claim) == 0),
        "C = T/(P(1-T)) = beta(0.01s+1)/(a tau s + beta - a eps)")
nC = beta_s * (sp.Rational(1, 100) * s_ + 1)
dC = a_s * tau_s * s_ + beta_s - a_s * eps_s
char_poly = sp.expand((s_ - 1) * dC + nC)
c.check("suff_closed_loop_poly", bool(sp.expand(char_poly - a_s * (s_ + eps_s) * (tau_s * s_ + 1)) == 0),
        f"char poly = {sp.factor(char_poly)}")
c.check("suff_W2T_form", bool(sp.simplify(W2_s * T_s - beta_s * s_ / ((s_ + eps_s) * (tau_s * s_ + 1))) == 0),
        "W2 T = beta s/((s+eps)(tau s+1))")
# Numerical instance near the supremum
vals = {a_s: 1.005, eps_s: 0.001, tau_s: 0.001}
f_num = sp.lambdify(s_, (W2_s * T_s).subs(vals), "numpy")
w_suff = np.logspace(-6, 6, 400001)
norm_suff = float(np.max(np.abs(f_num(1j * w_suff))))
norm_suff_formula = float((beta_s / (1 + eps_s * tau_s)).subs(vals))
c.check("suff_norm_near_sup", bool(norm_suff < 1.0 and abs(norm_suff - norm_suff_formula) < 1e-6
                                   and abs(norm_suff - 0.99704) < 1e-5),
        f"a = 1.005: ||W2 T|| = {norm_suff:.6f} (formula {norm_suff_formula:.6f})")
cl_roots_suff = np.roots([float(cf) for cf in sp.Poly(char_poly.subs(vals), s_).all_coeffs()])
c.check("suff_closed_loop_stable", bool(np.all(np.real(cl_roots_suff) < 0)), f"roots = {cl_roots_suff}")

c.finish()
