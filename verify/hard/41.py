"""Verification for Hard 41:
Eigenvalue assignment limitation for an unreachable system.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.41.hard")

# 1. Symbolic Characteristic Polynomial
k1, k2, s = sp.symbols("k1 k2 s", real=True)
A_sym = sp.Matrix([[0, 1], [0, 0]])
B_sym = sp.Matrix([[1], [0]])
K_sym = sp.Matrix([[k1, k2]])

A_cl_sym = A_sym - B_sym @ K_sym
expected_A_cl = sp.Matrix([[-k1, 1 - k2], [0, 0]])
c.check("closed_loop_matrix_form", bool(A_cl_sym == expected_A_cl), f"A_cl = {A_cl_sym}")

char_poly_sym = sp.simplify((s * sp.eye(2) - A_cl_sym).det())
expected_poly = s * (s + k1)
c.check("characteristic_polynomial_invariant", bool(char_poly_sym == expected_poly), f"det(sI - A_cl) = {char_poly_sym}")

# 2. Invariance of Eigenvalue 0
evals_cl = A_cl_sym.eigenvals()
c.check("eigenvalue_zero_always_present", bool(0 in evals_cl), "Eigenvalue 0 is an invariant eigenvalue for any k1, k2")

# Constant term is identically zero: impossible to achieve arbitrary constant term
poly_coeffs = sp.Poly(char_poly_sym, s).all_coeffs()
c.check("constant_term_zero", bool(poly_coeffs[-1] == 0), "Constant term a2 = 0 for all k1, k2")

# 3. Reachability Rank Defect
Wr = sp.Matrix.hstack(B_sym, A_sym @ B_sym)
rank_Wr = Wr.rank()
c.check("unreachable_rank_defect", bool(rank_Wr == 1), f"rank(Wr) = {rank_Wr} < 2")

# 4. Numerical Tests across Random Gains
np.random.seed(42)
all_zero_eigenvalue = True
for _ in range(10):
    k1_val = np.random.randn()
    k2_val = np.random.randn()
    A_cl_num = np.array([[-k1_val, 1.0 - k2_val], [0.0, 0.0]])
    evals_num = linalg.eigvals(A_cl_num)
    if not any(np.isclose(ev, 0.0, atol=1e-12) for ev in evals_num):
        all_zero_eigenvalue = False

c.check("numerical_zero_eval_always_holds", bool(all_zero_eigenvalue), "Eigenvalue 0 holds across random gains")

# 5. Dual ODE Simulation: Uncontrollable State x2(t) == x2(0)
k1_sim = 2.0
k2_sim = 1.0
A_cl_sim = np.array([[-k1_sim, 1.0 - k2_sim], [0.0, 0.0]])

def f_cl(t_val, x_val):
    return A_cl_sim @ x_val

x0 = np.array([1.0, 3.0])
t_eval = np.linspace(0, 5.0, 100)

sol_rk = integrate.solve_ivp(f_cl, (0, 5.0), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_cl, (0, 5.0), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Check x2(t) remains constant at 3.0
diff_x2 = float(np.max(np.abs(sol_rk.y[1] - 3.0)))
c.check("uncontrollable_state_invariant", bool(diff_x2 < 1e-12), f"diff_x2 = {diff_x2:.2e}")

# 6. Negative Control: Controllable Pair B = [0, 1]^T Can Assign Arbitrary Poles
B_ctrl = np.array([[0.0], [1.0]])
A_base = np.array([[0.0, 1.0], [0.0, 0.0]])
place_ctrl = linalg.solve_continuous_are(A_base, B_ctrl, np.eye(2), np.eye(1))
K_ctrl = B_ctrl.T @ place_ctrl
evals_ctrl = linalg.eigvals(A_base - B_ctrl @ K_ctrl)
c.check("negative_control_controllable_pair_stabilizable", bool(np.all(np.real(evals_ctrl) < 0)), "Controllable B achieves strictly negative eigenvalues")

c.finish()
