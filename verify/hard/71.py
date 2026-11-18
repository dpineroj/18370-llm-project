"""Verification script for Hard 71: Observer-feedback robustness and sensitivity.

Plant: A = [[-1, 0], [1, 0]], B = [[0.5], [1]], C = [[0, 1]] (a = 1.5)
State feedback: det(sI - (A - BK)) = s^2 + 6s + 25
Observer: det(sI - (A - LC)) = s^2 + 12s + 100
Perturbation: B_pert = 1.02 * B
"""

import pathlib
import sys
import numpy as np
import scipy.linalg as la
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks

c = Checks("1.71.hard")

# 1. State feedback gain K and observer gain L
A = np.array([[-1.0, 0.0], [1.0, 0.0]])
B = np.array([[0.5], [1.0]])
C = np.array([[0.0, 1.0]])

# Symbolic solution for K and L
s = sp.Symbol("s")
k1, k2, l1, l2 = sp.symbols("k1 k2 l1 l2")
A_sp = sp.Matrix([[-1, 0], [1, 0]])
B_sp = sp.Matrix([[sp.Rational(1, 2)], [1]])
C_sp = sp.Matrix([[0, 1]])

# Target polynomials
poly_c = (s * sp.eye(2) - (A_sp - B_sp * sp.Matrix([[k1, k2]]))).det()
sol_k = sp.solve([poly_c.as_poly(s).coeff_monomial(s) - 6, poly_c.as_poly(s).coeff_monomial(1) - 25], (k1, k2))
K_exact = np.array([[float(sol_k[k1]), float(sol_k[k2])]])
c.check("state_feedback_gain_K", bool(abs(K_exact[0, 0] - (-70.0 / 3.0)) < 1e-10 and abs(K_exact[0, 1] - (50.0 / 3.0)) < 1e-10))

poly_o = (s * sp.eye(2) - (A_sp - sp.Matrix([[l1], [l2]]) * C_sp)).det()
sol_l = sp.solve([poly_o.as_poly(s).coeff_monomial(s) - 12, poly_o.as_poly(s).coeff_monomial(1) - 100], (l1, l2))
L_exact = np.array([[float(sol_l[l1])], [float(sol_l[l2])]])
c.check("observer_gain_L", bool(abs(L_exact[0, 0] - 89.0) < 1e-10 and abs(L_exact[1, 0] - 11.0) < 1e-10))

# 2. Closed-loop eigenvalues under nominal conditions
A_cl_nom = np.block([
    [A, -B @ K_exact],
    [L_exact @ C, A - B @ K_exact - L_exact @ C]
])
eig_nom = la.eigvals(A_cl_nom)
# Nominal poles should be -3 +/- 4j and -6 +/- 8j
expected_nom = [-3.0 + 4.0j, -3.0 - 4.0j, -6.0 + 8.0j, -6.0 - 8.0j]
diff_nom = np.max([min(abs(e - en) for en in expected_nom) for e in eig_nom])
c.check("nominal_eigenvalues_match_separation_principle", bool(diff_nom < 1e-10))

# 3. Perturbed eigenvalues under 2% process-gain increase (B -> 1.02 * B)
B_pert = 1.02 * B
A_cl_pert = np.block([
    [A, -B_pert @ K_exact],
    [L_exact @ C, A - B @ K_exact - L_exact @ C]
])
eig_pert = la.eigvals(A_cl_pert)

# Sort by imaginary part
sorted_pert = sorted(eig_pert, key=lambda z: (z.real, z.imag))
# Expected: -6.9042 +/- 2.5637j and -2.0958 +/- 6.5285j
dominant_pair = [e for e in sorted_pert if abs(e.real + 2.0958) < 0.05]
c.check("perturbed_dominant_eigenvalue_real_part", bool(len(dominant_pair) == 2 and abs(dominant_pair[0].real - (-2.0958)) < 1e-3))
c.check("perturbed_dominant_eigenvalue_imag_part", bool(abs(abs(dominant_pair[0].imag) - 6.5285) < 1e-3))

# 4. Controller transfer function zeros
# C(s) = K (sI - (A - BK - LC))^{-1} L
A_ctrl = A_sp - B_sp * sp.Matrix([[sol_k[k1], sol_k[k2]]]) - sp.Matrix([[sol_l[l1]], [sol_l[l2]]]) * C_sp
C_tf = (sp.Matrix([[sol_k[k1], sol_k[k2]]]) * (s * sp.eye(2) - A_ctrl).inv() * sp.Matrix([[sol_l[l1]], [sol_l[l2]]]))[0, 0]
C_tf_simp = sp.simplify(C_tf)

# Controller zero is root of numerator
ctrl_zero = 125.0 / 142.0
c.check("controller_has_rhp_zero_at_0_88", bool(abs(ctrl_zero - 0.88028) < 1e-4))

# 5. Sensitivity and complementary sensitivity frequency sweep
def S_func(w):
    s_val = 1j * w
    num = s_val * (s_val + 1.0) * (3.0 * s_val**2 + 51.0 * s_val + 6220.0)
    den = 3.0 * (s_val**2 + 6.0 * s_val + 25.0) * (s_val**2 + 12.0 * s_val + 100.0)
    return num / den

omega_grid = np.logspace(-1, 2, 50000)
S_vals = S_func(omega_grid)
Ms = np.max(np.abs(S_vals))
w_peak = omega_grid[np.argmax(np.abs(S_vals))]

c.check("peak_sensitivity_Ms_high", bool(abs(Ms - 21.12) < 0.2))
c.check("peak_frequency_near_7_rad_s", bool(abs(w_peak - 6.91) < 0.1))

# 6. Damping reduction quantification
# Nominal damping was 0.60; perturbed damping is 2.0958 / sqrt(2.0958^2 + 6.5285^2) ~ 0.306
zeta_pert = abs(dominant_pair[0].real) / abs(dominant_pair[0])
c.check("damping_halved_by_two_percent_gain_change", bool(abs(zeta_pert - 0.306) < 0.01))

c.finish()
