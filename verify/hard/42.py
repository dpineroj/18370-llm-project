"""Verification for Hard 42:
Cayley-Hamilton theorem for diagonalizable matrices and power reduction.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.42.hard")

# 1. Symbolic Diagonalizable Proof for 2x2
lam1, lam2 = sp.symbols("lam1 lam2", real=True)
s = sp.symbols("s")

# Diagonal matrix Lambda
Lambda_sym = sp.Matrix([[lam1, 0], [0, lam2]])
char_poly_sym = sp.Poly((s * sp.eye(2) - Lambda_sym).det(), s)
# char_poly = s^2 - (lam1 + lam2)*s + lam1*lam2

# Evaluate char_poly(Lambda)
a1_sym = -(lam1 + lam2)
a2_sym = lam1 * lam2
poly_Lambda = sp.expand(Lambda_sym**2 + a1_sym * Lambda_sym + a2_sym * sp.eye(2))
c.check("symbolic_poly_Lambda_is_zero", bool(poly_Lambda == sp.zeros(2, 2)), "lambda(Lambda) = 0 identically")

# For general diagonalizable A = T Lambda T^{-1}:
# lambda(A) = T lambda(Lambda) T^{-1} = T * 0 * T^{-1} = 0
T_sym = sp.Matrix([[1, 2], [3, 4]])
A_sym = T_sym @ Lambda_sym @ T_sym.inv()
poly_A_sym = sp.expand(A_sym**2 + a1_sym * A_sym + a2_sym * sp.eye(2))
c.check("symbolic_similarity_invariance", bool(poly_A_sym == sp.zeros(2, 2)), "lambda(T Lambda T^{-1}) = T lambda(Lambda) T^{-1} = 0")

# 2. Numerical Verification across Dimensions 2, 3, 4
np.random.seed(42)
all_cayley_hamilton_passed = True
for dim in [2, 3, 4]:
    # Random diagonalizable matrix
    Q_mat, _ = linalg.qr(np.random.randn(dim, dim))
    diag_vals = np.linspace(-1.0, -dim, dim)
    A_mat = Q_mat @ np.diag(diag_vals) @ Q_mat.T

    # Characteristic polynomial coefficients via numpy / scipy
    # det(sI - A) = s^n + a1 s^{n-1} + ... + an
    poly_coeffs = np.poly(A_mat)  # highest degree first: [1, a1, a2, ..., an]

    # Evaluate poly(A)
    poly_A = np.zeros((dim, dim))
    for p_idx, coeff in enumerate(poly_coeffs):
        power = dim - p_idx
        if power == 0:
            poly_A += coeff * np.eye(dim)
        else:
            poly_A += coeff * np.linalg.matrix_power(A_mat, power)

    res_norm = float(linalg.norm(poly_A))
    if res_norm > 1e-11:
        all_cayley_hamilton_passed = False

c.check("numerical_cayley_hamilton_zero", bool(all_cayley_hamilton_passed), "lambda(A) = 0 to within 1e-11 across dims 2, 3, 4")

# 3. Power Reduction of A^k for k >= n
dim = 3
Q_mat, _ = linalg.qr(np.random.randn(dim, dim))
A_3 = Q_mat @ np.diag([-1.0, -2.0, -3.0]) @ Q_mat.T
poly_3 = np.poly(A_3)  # [1, a1, a2, a3]

# Verify A^3 = -a1 A^2 - a2 A - a3 I
A3_direct = np.linalg.matrix_power(A_3, 3)
A3_reduced = -poly_3[1] * np.linalg.matrix_power(A_3, 2) - poly_3[2] * A_3 - poly_3[3] * np.eye(3)
diff_A3 = float(linalg.norm(A3_direct - A3_reduced))
c.check("A_n_power_reduction", bool(diff_A3 < 1e-11), f"diff_A3 = {diff_A3:.2e}")

# Verify A^5 reduction using polynomial division remainder
# s^5 / lambda(s) = q(s) with remainder r(s) = r0 + r1*s + r2*s^2
poly_s5 = [1.0, 0.0, 0.0, 0.0, 0.0, 0.0]
_, rem_poly = np.polydiv(poly_s5, poly_3)
# rem_poly has degree < 3
rem_coeffs = rem_poly  # [r2, r1, r0]
A5_direct = np.linalg.matrix_power(A_3, 5)
A5_reduced = rem_coeffs[0] * np.linalg.matrix_power(A_3, 2) + rem_coeffs[1] * A_3 + rem_coeffs[2] * np.eye(3)
diff_A5 = float(linalg.norm(A5_direct - A5_reduced))
c.check("higher_power_polynomial_remainder", bool(diff_A5 < 1e-10), f"diff_A5 = {diff_A5:.2e}")

# 4. Dual ODE Simulation
def f_ode(t_v, x_v):
    return A_3 @ x_v

x0 = np.array([1.0, -1.0, 2.0])
t_eval = np.linspace(0, 3.0, 100)
sol_rk = integrate.solve_ivp(f_ode, (0, 3.0), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_ode, (0, 3.0), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# 5. Negative Control: Arbitrary Polynomial p(A) != 0
# For example p(s) = s^3 + 1 != lambda(s)
poly_arb = np.linalg.matrix_power(A_3, 3) + np.eye(3)
norm_arb = float(linalg.norm(poly_arb))
c.check("negative_control_arbitrary_poly_nonzero", bool(norm_arb > 1.0), f"norm(p(A)) = {norm_arb:.2f} != 0")

c.finish()
