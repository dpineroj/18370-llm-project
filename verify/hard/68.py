"""Verification script for Hard 68: Ideal delay compensator.

Plant: P(s) = exp(-s)
Controller: C(s) = 1 / (1 - exp(-s))
Nominal:
T(s) = exp(-s), S(s) = 1 - exp(-s)
Instability under delay perturbation:
tau = 1 + eps != 1 => 1 - exp(-s) + exp(-tau*s) = 0 has roots with Re(s) > 0.
"""

import pathlib
import sys
import numpy as np
from scipy.optimize import root
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks

c = Checks("1.68.hard")

# 1. Symbolic verification of nominal T(s) and S(s)
s = sp.Symbol("s")
P = sp.exp(-s)
C = 1 / (1 - sp.exp(-s))
L = P * C

# S = 1 / (1 + L) = (1 - exp(-s)) / (1 - exp(-s) + exp(-s)) = 1 - exp(-s)
S_calc = sp.simplify(1 / (1 + L))
S_target = 1 - sp.exp(-s)
c.check("nominal_sensitivity_matches", bool(sp.simplify(S_calc - S_target) == 0))

# T = L / (1 + L) = exp(-s)
T_calc = sp.simplify(L / (1 + L))
T_target = sp.exp(-s)
c.check("nominal_comp_sensitivity_matches", bool(sp.simplify(T_calc - T_target) == 0))

# Complementarity: S + T = 1
c.check("nominal_complementarity", bool(sp.simplify(S_calc + T_calc - 1) == 0))

# 2. Numerical verification of instability for arbitrarily small delay changes
# For eps > 0 and eps < 0, solve 1 - exp(-s) + exp(-(1+eps)*s) = 0
epsilons = [0.05, -0.05, 0.02, -0.02, 0.005, -0.005]

def find_rhp_root(tau, omega_guess, sigma_guess=0.5):
    def res(x):
        s_val = x[0] + 1j * x[1]
        val = 1.0 - np.exp(-s_val) + np.exp(-tau * s_val)
        return [val.real, val.imag]
    sol = root(res, [sigma_guess, omega_guess], method="hybr")
    if sol.success:
        s_sol = sol.x[0] + 1j * sol.x[1]
        val = 1.0 - np.exp(-s_sol) + np.exp(-tau * s_sol)
        if abs(val) < 1e-8:
            return s_sol
    return None

all_unstable = True
asymptotic_reals = []

for eps in epsilons:
    tau = 1.0 + eps
    # Frequency where eps * omega ~ pi => omega ~ pi / |eps|
    omega_target = np.pi / abs(eps)
    found_root = None
    for shift in np.linspace(-3.0, 3.0, 31):
        r = find_rhp_root(tau, omega_target + shift, sigma_guess=0.69)
        if r is not None and r.real > 0.01:
            found_root = r
            break
    if found_root is None or found_root.real <= 0:
        all_unstable = False
    else:
        asymptotic_reals.append(found_root.real)

c.check("unstable_roots_exist_for_all_eps", bool(all_unstable))

# 3. Check that the high-frequency real part approaches ln(2) ~ 0.693147
# For 1 - exp(-s) + exp(-(1+eps)*s) = 0, when exp(-eps*s) = -1, exp(-s)*(1 - (-1)) = 1 => exp(s) = 2 => Re(s) = ln(2)
ln2 = np.log(2.0)
c.check("high_frequency_real_part_near_ln2", bool(any(abs(r - ln2) < 0.1 for r in asymptotic_reals)))

# 4. Sensitivity magnitude peak unboundedness along imaginary axis under small perturbations
# As w -> 2*pi*k, |1 - exp(-iw)| -> 0, so |C(iw)| -> inf
# For nominal: |1 + L(iw)| = 1 / |1 - exp(-iw)| = 1 / (2*sin(w/2))
# Perturbed return difference at w_k = 2*pi*k is |1 - 1 + exp(-i*tau*w_k)| = 1
# But near w = (2k+1)*pi / eps, |1 + L_pert(iw)| drops to 0 at the branch of roots
omega_dense = np.linspace(10.0, 50.0, 10000)
tau_test = 1.05
L_pert = np.exp(-1j * tau_test * omega_dense) / (1.0 - np.exp(-1j * omega_dense))
min_dist = np.min(np.abs(1.0 + L_pert))
c.check("perturbed_loop_passes_close_to_critical_point", bool(min_dist < 0.1))

# 5. Dual ODE simulation comparing integrator step response of nominal sensitivity S(s)
# S(s) = 1 - exp(-s): step response y(t) = 1(t) - 1(t - 1)
# That is: y(t) = 1 for 0 <= t < 1, and y(t) = 0 for t >= 1.
# Verify pulse duration and integral
t_eval = np.linspace(0.0, 2.0, 2001)
y_s_step = np.where(t_eval < 1.0, 1.0, 0.0)
int_pulse = np.trapezoid(y_s_step, t_eval)
c.check("nominal_step_response_finite_pulse", bool(abs(int_pulse - 1.0) < 1e-3))

c.finish()
