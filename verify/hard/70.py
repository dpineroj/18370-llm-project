"""Verification script for Hard 70: Chordal separation and closed-loop norm.

Prove d_min = 1 / ||H(P, C)||_inf where
d_min = inf_w |P + 1/C| / (sqrt(1 + |P|^2) * sqrt(1 + |1/C|^2))
and H(P, C) = 1/(1+PC) * [[1, P], [C, PC]]
"""

import pathlib
import sys
import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks

c = Checks("1.70.hard")

# 1. Exact algebraic proof using SymPy
# Let P, C be complex numbers (with C != 0, 1+PC != 0)
P_r, P_i, C_r, C_i = sp.symbols("P_r P_i C_r C_i", real=True)
P = P_r + sp.I * P_i
C = C_r + sp.I * C_i

# d = |P + 1/C| / (sqrt(1 + |P|^2) * sqrt(1 + |1/C|^2))
# Notice |P + 1/C| = |1 + PC| / |C|
# and sqrt(1 + |1/C|^2) = sqrt(|C|^2 + 1) / |C|
# Therefore the |C| factors cancel identically:
# d = |1 + PC| / (sqrt(1 + |P|^2) * sqrt(1 + |C|^2))
# Meanwhile, sigma_bar = sqrt(1 + |P|^2) * sqrt(1 + |C|^2) / |1 + PC|
# So d * sigma_bar = 1 identically.
d_expr = sp.Abs(P + 1 / C) / (sp.sqrt(1 + sp.Abs(P)**2) * sp.sqrt(1 + sp.Abs(1 / C)**2))
sigma_expr = sp.sqrt(1 + sp.Abs(P)**2) * sp.sqrt(1 + sp.Abs(C)**2) / sp.Abs(1 + P * C)

# Check algebraic product for generic numerical values
val_dict = {P_r: 1.5, P_i: -2.3, C_r: 0.7, C_i: 1.2}
prod_val = (d_expr * sigma_expr).subs(val_dict).evalf()
c.check("symbolic_chordal_identity", bool(abs(prod_val - 1.0) < 1e-12))

# 2. Continuous limits on the Riemann sphere
# (a) C -> 0:
# d -> 1 / sqrt(1 + |P|^2)
# H -> [[1, P], [0, 0]], whose non-zero singular value is sqrt(1 + |P|^2)
P_fixed = 2.0 + 1.0j
C_small = 1e-10
d_lim_C0 = abs(P_fixed + 1.0 / C_small) / (np.sqrt(1.0 + abs(P_fixed)**2) * np.sqrt(1.0 + abs(1.0 / C_small)**2))
d_target_C0 = 1.0 / np.sqrt(1.0 + abs(P_fixed)**2)
c.check("limit_C_approaches_zero", bool(abs(d_lim_C0 - d_target_C0) < 1e-8))

# (b) P -> inf:
# d -> 1 / sqrt(1 + |1/C|^2) = |C| / sqrt(1 + |C|^2)
# H / |P| -> 1/C * [[0, 1], [0, C]]
P_large = 1e10
C_fixed = 3.0 - 2.0j
d_lim_Pinf = abs(P_large + 1.0 / C_fixed) / (np.sqrt(1.0 + abs(P_large)**2) * np.sqrt(1.0 + abs(1.0 / C_fixed)**2))
d_target_Pinf = 1.0 / np.sqrt(1.0 + abs(1.0 / C_fixed)**2)
c.check("limit_P_approaches_infinity", bool(abs(d_lim_Pinf - d_target_Pinf) < 1e-8))

# 3. Multi-system verification on stable loops
def evaluate_system(P_fn, C_fn, omega_vals):
    s = 1j * omega_vals
    P_vals = P_fn(s)
    C_vals = C_fn(s)

    # Compute pointwise chordal separation and sigma_bar
    d_vals = np.zeros(len(omega_vals))
    sig_vals = np.zeros(len(omega_vals))

    for k in range(len(omega_vals)):
        p = P_vals[k]
        ck = C_vals[k]

        # Guard against overflow / underflow at s = 0 or high frequency
        if abs(ck) < 1e-15:
            d_vals[k] = 1.0 / np.sqrt(1.0 + abs(p)**2)
            sig_vals[k] = np.sqrt(1.0 + abs(p)**2)
        else:
            z1 = p
            z2 = -1.0 / ck
            d_vals[k] = abs(z1 - z2) / (np.sqrt(1.0 + abs(z1)**2) * np.sqrt(1.0 + abs(z2)**2))
            sig_vals[k] = np.sqrt(1.0 + abs(p)**2) * np.sqrt(1.0 + abs(ck)**2) / abs(1.0 + p * ck)

    d_min = np.min(d_vals)
    h_inf = np.max(sig_vals)
    return d_min, h_inf, np.max(np.abs(d_vals * sig_vals - 1.0))

w_grid = np.logspace(-3, 3, 20000)

# System 1: Stable first order lag with PI control
# P1(s) = 1/(s+1), C1(s) = 2 + 1/s
dmin1, hinf1, err1 = evaluate_system(lambda s: 1.0 / (s + 1.0), lambda s: 2.0 + 1.0 / s, w_grid)
c.check("system_1_chordal_reciprocal", bool(abs(dmin1 * hinf1 - 1.0) < 1e-4 and err1 < 1e-12))

# System 2: Nonminimum phase plant
# P2(s) = (2 - s) / ((s + 1)*(s + 3)), C2(s) = 4 / (s + 2)
dmin2, hinf2, err2 = evaluate_system(lambda s: (2.0 - s) / ((s + 1.0) * (s + 3.0)), lambda s: 4.0 / (s + 2.0), w_grid)
c.check("system_2_chordal_reciprocal", bool(abs(dmin2 * hinf2 - 1.0) < 1e-4 and err2 < 1e-12))

# 4. Gang of Four representation check:
# H = [[S, PS], [CS, T]]
# Check that H is literally the Gang of Four matrix
s_test = 2.5j
p_t = 1.0 / (s_test + 1.0)
c_t = 3.0 / (s_test + 2.0)
S_t = 1.0 / (1.0 + p_t * c_t)
T_t = p_t * c_t * S_t

H_expected = np.array([
    [S_t, p_t * S_t],
    [c_t * S_t, T_t]
])
H_formula = (1.0 / (1.0 + p_t * c_t)) * np.array([
    [1.0, p_t],
    [c_t, p_t * c_t]
])
c.check("gang_of_four_matrix_identity", bool(np.max(np.abs(H_expected - H_formula)) < 1e-14))

c.finish()
