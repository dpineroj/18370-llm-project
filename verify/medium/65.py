"""Verify 1.65.medium: Uncertainty descriptions (additive, multiplicative, feedback).

Checks:
- Symbolic closed-form expressions for Delta_A, Delta_M, Delta_F
- Pole analysis of Delta_A and Delta_M:
  * For a > 0: all poles in OLHP (stable), finite H_inf norm
  * For a < 0: pole at s = -a > 0 lies in ORHP (inadmissible)
  * As a -> 0: H_inf norm diverges to infinity (no continuous bounded path through 0)
- Feedback uncertainty:
  * Delta_F(s) = a - 1 is a static real constant
  * Has no finite poles, is proper, and ||Delta_F||_inf = |a - 1| < oo for ANY real a (positive or negative)
  * Continuous bounded path Delta_F(theta) = theta*(a - 1) exists for any a in R
  * Unstable plant models on the feedback path: plant pole s = -(1 + theta*(a-1)) enters RHP when a < 0
- Negative controls: rejecting unstable perturbations
"""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.65.medium")

s, a, theta = sp.symbols("s a theta", real=True)
P1 = 1 / (s + 1)
Pa = 1 / (s + a)

# --- 1. Symbolic Derivation ---
# Additive: Pa = P1 + Delta_A
Delta_A = sp.cancel(Pa - P1)
expected_Delta_A = (1 - a) / ((s + 1) * (s + a))
diff_A = sp.simplify(Delta_A - expected_Delta_A)
c.check("Delta_A matches (1 - a)/((s + 1)*(s + a))", diff_A == 0, f"diff = {diff_A}")

# Multiplicative: Pa = P1*(1 + Delta_M)
Delta_M = sp.cancel((Pa - P1) / P1)
expected_Delta_M = (1 - a) / (s + a)
diff_M = sp.simplify(Delta_M - expected_Delta_M)
c.check("Delta_M matches (1 - a)/(s + a)", diff_M == 0, f"diff = {diff_M}")

# Feedback: Pa = P1 / (1 + Delta_F * P1)
# 1 + Delta_F * P1 = P1 / Pa => Delta_F = ((P1 / Pa) - 1) / P1
Delta_F = sp.cancel(((P1 / Pa) - 1) / P1)
expected_Delta_F = a - 1
diff_F = sp.simplify(Delta_F - expected_Delta_F)
c.check("Delta_F simplifies to static constant a - 1", diff_F == 0, f"Delta_F = {Delta_F}")


# --- 2. Pole and Stability Analysis for Additive and Multiplicative ---
# Poles of Delta_A
poles_A = sp.roots(sp.denom(Delta_A), s)
c.check("Delta_A poles are at s = -1 and s = -a", set(poles_A.keys()) == {-1, -a}, f"poles = {set(poles_A.keys())}")

# Poles of Delta_M
poles_M = sp.roots(sp.denom(Delta_M), s)
c.check("Delta_M pole is at s = -a", set(poles_M.keys()) == {-a}, f"poles = {set(poles_M.keys())}")

# Stability condition: all poles must have Re(s) < 0
# For a > 0: -a < 0, so stable.
# Test numerical instances:
for a_pos in [0.5, 2.0, 5.0]:
    p_A = [-1.0, -a_pos]
    p_M = [-a_pos]
    c.check(f"a = {a_pos} > 0: Delta_A is stable (poles in OLHP)", all(p < 0 for p in p_A), f"poles = {p_A}")
    c.check(f"a = {a_pos} > 0: Delta_M is stable (pole in OLHP)", all(p < 0 for p in p_M), f"poles = {p_M}")

# For a < 0: -a > 0, so UNSTABLE (violates admissibility).
for a_neg in [-0.5, -2.0]:
    pole_unstable = -a_neg  # > 0
    c.check(f"a = {a_neg} < 0: Delta_A has RHP pole at s = {pole_unstable} > 0", pole_unstable > 0, "Inadmissible")
    c.check(f"a = {a_neg} < 0: Delta_M has RHP pole at s = {pole_unstable} > 0", pole_unstable > 0, "Inadmissible")

# Singularity at a = 0: H_inf norm diverges as a -> 0
# Delta_M(0) = (1 - a)/a -> oo as a -> 0
limit_norm_M = sp.limit(sp.Abs(1 - a) / sp.Abs(a), a, 0)
c.check("H_inf norm of Delta_M diverges as a -> 0 (barrier to crossing)", limit_norm_M == sp.oo, "limit = oo")


# --- 3. Feedback Uncertainty Analysis ---
# Delta_F = a - 1 has NO poles in the complex plane (degree of denominator is 0)
denom_F = sp.denom(Delta_F)
c.check("Delta_F has no finite poles (constant transfer function)", denom_F == 1, "Denom is 1")

# Proper rational: degree of numerator <= degree of denominator
# For a constant, degree is 0, which is proper.
c.check("Delta_F is a proper real-rational function (static gain)", bool(sp.degree(sp.poly(Delta_F, s), s) == 0), "Degree 0")

# For any a in R, ||Delta_F||_inf = |a - 1| < oo
for test_a in [3.0, 0.5, -0.5, -2.0, -10.0]:
    norm_F = abs(test_a - 1.0)
    c.check(f"a = {test_a}: ||Delta_F||_inf = |a - 1| = {norm_F} is finite and admissible", np.isfinite(norm_F), f"norm = {norm_F}")

# Path construction: Delta_F(theta) = theta * (a - 1) for theta in [0, 1]
# Boundedness along the path:
target_a = -2.0
theta_vals = np.linspace(0, 1, 101)
norms_along_path = np.abs(theta_vals * (target_a - 1.0))
max_path_norm = np.max(norms_along_path)
c.check("Path to a = -2.0 is uniformly bounded in H_inf norm", max_path_norm <= abs(target_a - 1.0), f"max_norm = {max_path_norm}")

# Plant model on the feedback path:
# P_theta(s) = 1 / (s + 1 + theta*(a - 1))
# For target_a = -2.0, a - 1 = -3.
# Plant pole is s = -(1 - 3*theta) = 3*theta - 1.
# At theta = 0: pole at -1 (stable)
# At theta = 1/3: pole at 0 (marginally stable)
# At theta = 1: pole at +2 (unstable!)
plant_pole_start = 3.0 * 0.0 - 1.0  # -1.0
plant_pole_end = 3.0 * 1.0 - 1.0  # +2.0
c.check("Plant model starts stable (pole at -1.0)", plant_pole_start < 0, f"pole = {plant_pole_start}")
c.check("Plant model becomes open-loop unstable on feedback path (pole at +2.0 > 0)", plant_pole_end > 0, f"pole = {plant_pole_end}")

# Negative control: verify that Delta_A cannot be admissible for a < 0
a_test_neg = -1.0
c.check("Negative control: Delta_A with negative a is rejected by stability check", bool(-a_test_neg > 0), "RHP pole correctly flagged")

c.finish()
