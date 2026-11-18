"""Verification for Hard 33:
Diagonal and real modal forms for distinct real and complex eigenvalues.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.33.hard")

# 1. Part (a): Symbolic proof of linear independence via induction / Vandermonde
# For distinct eigenvalues lambda_1, lambda_2, lambda_3, prove that c1*v1 + c2*v2 + c3*v3 = 0 forces c_i = 0
lam1, lam2, lam3 = sp.symbols("lam1 lam2 lam3", real=True)
# Apply A: c1*lam1 + c2*lam2 + c3*lam3 = 0; apply A^2: c1*lam1^2 + c2*lam2^2 + c3*lam3^2 = 0
Vand = sp.Matrix([[1, 1, 1], [lam1, lam2, lam3], [lam1**2, lam2**2, lam3**2]])
det_V = sp.factor(Vand.det())
expected_det_V = (lam2 - lam1) * (lam3 - lam1) * (lam3 - lam2)
c.check("vandermonde_independence_determinant", bool(sp.simplify(det_V - expected_det_V) == 0), f"det(V) = {det_V}")

# 2. Part (b): Distinct Real Eigenvalues Diagonalization
np.random.seed(123)
dim = 3
# Construct matrix with known real distinct eigenvalues
Q_orth, _ = linalg.qr(np.random.randn(dim, dim))
D_real = np.diag([2.0, -1.5, 3.5])
A_real = Q_orth @ D_real @ Q_orth.T

evals_r, evecs_r = linalg.eig(A_real)
T_r = evecs_r
Lambda_diag = linalg.inv(T_r) @ A_real @ T_r

diff_diag = float(np.max(np.abs(Lambda_diag - np.diag(np.diag(Lambda_diag)))))
c.check("real_eigenvalues_diagonalized", bool(diff_diag < 1e-10), f"off_diag_max = {diff_diag:.2e}")
sorted_evals_calc = np.sort(np.real(np.diag(Lambda_diag)))
sorted_evals_true = np.sort(np.diag(D_real))
c.check("real_eigenvalues_match", bool(np.allclose(sorted_evals_calc, sorted_evals_true)), "Eigenvalues match true spectrum")

# 3. Part (c): Complex-Conjugate Eigenvalue Pairs Real Modal Form
# 2x2 case: A with eigenvalues sigma +/- i omega
sigma_val = -1.2
omega_val = 3.4
Block_target = np.array([[sigma_val, omega_val], [-omega_val, sigma_val]])

# Similarity transform to create a general real matrix A
S_mat = np.array([[1.5, -0.8], [0.4, 2.1]])
A_complex = S_mat @ Block_target @ linalg.inv(S_mat)

evals_c, evecs_c = linalg.eig(A_complex)
# Identify eigenvalue with positive imaginary part
idx_pos = 0 if np.imag(evals_c[0]) > 0 else 1
lam_pos = evals_c[idx_pos]
v_pos = evecs_c[:, idx_pos]

v_R = np.real(v_pos)
v_I = np.imag(v_pos)

# Transformation matrix T_modal = [v_R, v_I]
T_modal = np.column_stack([v_R, v_I])
c.check("modal_transformation_invertible", bool(abs(linalg.det(T_modal)) > 1e-4), f"det(T) = {linalg.det(T_modal):.4f}")

# Verify A * [v_R, v_I] = [v_R, v_I] * [[sigma, omega], [-omega, sigma]]
A_T = A_complex @ T_modal
T_Block = T_modal @ np.array([[np.real(lam_pos), np.imag(lam_pos)], [-np.imag(lam_pos), np.real(lam_pos)]])
diff_modal = float(np.max(np.abs(A_T - T_Block)))
c.check("real_modal_block_identity", bool(diff_modal < 1e-10), f"diff_modal = {diff_modal:.2e}")

A_modal = linalg.inv(T_modal) @ A_complex @ T_modal
diff_block = float(np.max(np.abs(A_modal - np.array([[sigma_val, omega_val], [-omega_val, sigma_val]]))))
c.check("real_modal_form_achieved", bool(diff_block < 1e-10), f"diff_block = {diff_block:.2e}")

# 4. 4x4 Combined System (2 real, 1 complex-conjugate pair)
# Target modal block
A_4x4_modal = linalg.block_diag([-0.5], [-2.0], [[-1.0, 4.0], [-4.0, -1.0]])
T_rand = np.random.randn(4, 4)
A_4x4 = T_rand @ A_4x4_modal @ linalg.inv(T_rand)

evals_4, evecs_4 = linalg.eig(A_4x4)
# Sort out real and complex
cols = []
for i in range(4):
    if np.isclose(np.imag(evals_4[i]), 0.0):
        cols.append(np.real(evecs_4[:, i]))

# Find the complex eigenvalue with positive imaginary part
idx_c = [i for i in range(4) if np.imag(evals_4[i]) > 1e-6][0]
cols.append(np.real(evecs_4[:, idx_c]))
cols.append(np.imag(evecs_4[:, idx_c]))

T_4x4_constructed = np.column_stack(cols)
A_4x4_trans = linalg.inv(T_4x4_constructed) @ A_4x4 @ T_4x4_constructed
# Check that the 2x2 complex block is of the form [[sigma, omega], [-omega, sigma]]
block_2x2 = A_4x4_trans[2:4, 2:4]
c.check("4x4_diagonal_real_block", bool(np.isclose(block_2x2[0, 0], block_2x2[1, 1], atol=1e-8)), "sigma elements equal")
c.check("4x4_skew_real_block", bool(np.isclose(block_2x2[0, 1], -block_2x2[1, 0], atol=1e-8)), "omega elements skew-symmetric")

# 5. Dual ODE Simulation
def f_orig(t, x):
    return A_complex @ x

def f_modal(t, z):
    return Block_target @ z

x0 = np.array([1.5, -2.0])
z0 = linalg.inv(T_modal) @ x0

t_eval = np.linspace(0, 4.0, 100)
sol_rk = integrate.solve_ivp(f_orig, (0, 4.0), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_orig, (0, 4.0), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)
diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Compare modal solution transformed back: x_reconstructed = T_modal @ z(t)
sol_z = integrate.solve_ivp(f_modal, (0, 4.0), z0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
x_recon = T_modal @ sol_z.y
diff_recon = float(np.max(np.abs(sol_rk.y - x_recon)))
c.check("modal_ode_equivalence", bool(diff_recon < 1e-8), f"diff_recon = {diff_recon:.2e}")

# 6. Negative Control: Defective Jordan Matrix cannot be diagonalized
# A_defective = [[2, 1], [0, 2]]
A_defective = np.array([[2.0, 1.0], [0.0, 2.0]])
evals_def, evecs_def = linalg.eig(A_defective)
# Both columns of evecs_def are collinear (only 1 independent eigenvector)
rank_evecs = np.linalg.matrix_rank(evecs_def)
c.check("negative_control_defective_rank_deficient", bool(rank_evecs == 1), "Defective matrix has rank(eigenvectors) = 1 < 2")

# Re-check (2026-11-18): why the real modal T is invertible.
# [v_R, v_I] = [v, conj v] M with M = [[1/2, 1/(2i)], [1/2, -1/(2i)]]; det M != 0, so the spans agree.
vr_s, vi_s = sp.symbols("v_R v_I")
v_s = vr_s + sp.I * vi_s
vbar_s = vr_s - sp.I * vi_s
M_change = sp.Matrix([[sp.Rational(1, 2), 1 / (2 * sp.I)], [sp.Rational(1, 2), -1 / (2 * sp.I)]])
recon = sp.Matrix([[v_s, vbar_s]]) * M_change
c.check("span_change_of_basis", bool(sp.simplify(recon[0] - vr_s) == 0 and sp.simplify(recon[1] - vi_s) == 0
                                      and sp.simplify(M_change.det()) != 0),
        f"det M = {sp.simplify(M_change.det())}")
# Random real 6x6 with spectrum {-1, 2, -0.5 +- 3i, 1 +- 0.7i}: complex eigvec matrix rank 6 and real T rank 6.
rng = np.random.default_rng(7)
blocks = linalg.block_diag(-1.0, 2.0, np.array([[-0.5, 3.0], [-3.0, -0.5]]), np.array([[1.0, 0.7], [-0.7, 1.0]]))
S_rand = rng.standard_normal((6, 6))
A_rand = S_rand @ blocks @ np.linalg.inv(S_rand)
ev_r, V_r = np.linalg.eig(A_rand)
cols = []
for i_e, lam_e in enumerate(ev_r):
    if abs(lam_e.imag) < 1e-9:
        cols.append(V_r[:, i_e].real / np.linalg.norm(V_r[:, i_e].real))
    elif lam_e.imag > 0:
        cols.append(V_r[:, i_e].real)
        cols.append(V_r[:, i_e].imag)
T_rand = np.column_stack(cols)
c.check("complex_eigvecs_independent", bool(np.linalg.matrix_rank(V_r) == 6), f"rank of complex eigvec matrix = {np.linalg.matrix_rank(V_r)}")
c.check("real_modal_T_full_rank", bool(np.linalg.matrix_rank(T_rand) == 6 and np.isrealobj(T_rand)),
        f"rank(T_real) = {np.linalg.matrix_rank(T_rand)}, cond = {np.linalg.cond(T_rand):.2e}")

c.finish()
