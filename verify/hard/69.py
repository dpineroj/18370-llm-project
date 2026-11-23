"""Verification script for Hard 69: H-infinity control matrix singular values and chordal distance.

Matrix: H(P, C) = 1/(1+PC) * [[1, P], [C, PC]]
Singular values:
sigma_2 = 0
sigma_1 = sqrt((1 + |P|^2)(1 + |C|^2)) / |1 + PC|
Relation to chordal distance:
d(P, -1/C) = |P + 1/C| / (sqrt(1 + |P|^2) * sqrt(1 + |1/C|^2)) = 1 / sigma_1
"""

import pathlib
import sys
import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks
from _lib.answer import final_answer_text  # noqa: E402

c = Checks("1.69.hard")

# 1. Symbolic derivation of singular values
# H is rank 1: H = (1/(1+PC)) * [1, C]^T * [1, P]
# Singular values of u * v^T are 0 and ||u||_2 * ||v||_2
P_sym, C_sym = sp.symbols("P C", complex=True)
u = sp.Matrix([[1], [C_sym]]) / (1 + P_sym * C_sym)
v = sp.Matrix([[1], [sp.conjugate(P_sym)]]) # so v^H = [1, P]

norm_u_sq = (u.H * u)[0, 0]
norm_v_sq = (v.H * v)[0, 0]

# ||u||_2^2 = (1 + |C|^2) / |1 + PC|^2
# ||v||_2^2 = (1 + |P|^2)
sigma_sq = sp.simplify(norm_u_sq * norm_v_sq)

# Also check det(H) == 0 identically
H_sym = sp.Matrix([[1, P_sym], [C_sym, P_sym * C_sym]]) / (1 + P_sym * C_sym)
det_H = sp.simplify(H_sym.det())
c.check("matrix_determinant_zero", bool(det_H == 0))

# 2. Numerical validation across 200 random complex (P, C) pairs
np.random.seed(42)
max_err_svd = 0.0
max_err_chordal = 0.0

for _ in range(200):
    P_val = np.random.randn() + 1j * np.random.randn()
    C_val = np.random.randn() + 1j * np.random.randn()
    # Avoid exact cancellation 1 + PC = 0
    if abs(1.0 + P_val * C_val) < 0.1:
        continue

    H_val = (1.0 / (1.0 + P_val * C_val)) * np.array([
        [1.0, P_val],
        [C_val, P_val * C_val]
    ])

    sv = np.linalg.svd(H_val, compute_uv=False)
    sigma_max_numerical = sv[0]
    sigma_min_numerical = sv[1]

    # Theoretical formula
    sigma_max_formula = np.sqrt((1.0 + abs(P_val)**2) * (1.0 + abs(C_val)**2)) / abs(1.0 + P_val * C_val)

    err_max = abs(sigma_max_numerical - sigma_max_formula)
    err_min = abs(sigma_min_numerical - 0.0)
    max_err_svd = max(max_err_svd, err_max, err_min)

    # Chordal distance between P and -1/C:
    # d(z1, z2) = |z1 - z2| / (sqrt(1 + |z1|^2) * sqrt(1 + |z2|^2))
    z1 = P_val
    z2 = -1.0 / C_val
    d_chordal = abs(z1 - z2) / (np.sqrt(1.0 + abs(z1)**2) * np.sqrt(1.0 + abs(z2)**2))

    err_chordal = abs(d_chordal * sigma_max_formula - 1.0)
    max_err_chordal = max(max_err_chordal, err_chordal)

c.check("svd_numerical_agreement", bool(max_err_svd < 1e-12))
c.check("chordal_distance_reciprocal_identity", bool(max_err_chordal < 1e-12))

# 3. Dynamic system test: Plant and controller frequency sweep
omega = np.logspace(-2, 3, 5000)
s = 1j * omega

P_dyn = 2.0 / (s + 1.0)
C_dyn = (s + 3.0) / (s + 5.0)

H_norm_grid = np.zeros(len(omega))
d_grid = np.zeros(len(omega))

for i in range(len(omega)):
    p = P_dyn[i]
    k = C_dyn[i]
    H_mat = (1.0 / (1.0 + p * k)) * np.array([[1.0, p], [k, p * k]])
    H_norm_grid[i] = np.linalg.norm(H_mat, 2)

    z1 = p
    z2 = -1.0 / k
    d_grid[i] = abs(z1 - z2) / (np.sqrt(1.0 + abs(z1)**2) * np.sqrt(1.0 + abs(z2)**2))

h_inf_norm = np.max(H_norm_grid)
d_min = np.min(d_grid)

c.check("dynamic_system_h_inf_reciprocal", bool(abs(h_inf_norm * d_min - 1.0) < 1e-6))

# 4. Limit behavior at high frequency (P -> 0, C -> C_inf)
p_inf = 0.0
c_inf = 1.0
sigma_inf = np.sqrt((1.0 + p_inf**2) * (1.0 + c_inf**2)) / abs(1.0 + p_inf * c_inf)
c.check("high_frequency_limit_consistent", bool(abs(sigma_inf - np.sqrt(2.0)) < 1e-12))


submitted = final_answer_text("hard", 69)
c.check("submitted singular-value derivation included", "nonzero eigenvalue of $HH^*$" in submitted)

c.finish()
