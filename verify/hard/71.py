"""Verification script for Hard 71: observer-based output feedback, 2% gain change, sensitivity.

Problem convention (stated in the problem): det(sI - A - BK) and det(sI - A - LC),
so u = K xhat and xhat' = A xhat + B u + L (C xhat - y).
Plant: A = [[-1, 0], [1, 0]], B = [[a-1], [1]], C = [[0, 1]], a = 1.5.
Controller written as u = -C(s) y, loop L = P C, S = 1/(1+L), T = L/(1+L).
Perturbation: B -> 1.02 B in the plant only.
"""

import pathlib
import sys

import numpy as np
import scipy.linalg as la
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks

c = Checks("1.71.hard")
s = sp.Symbol("s")
k1, k2, l1, l2 = sp.symbols("k1 k2 l1 l2")
R = sp.Rational
A = sp.Matrix([[-1, 0], [1, 0]])
B = sp.Matrix([[R(1, 2)], [1]])
Cm = sp.Matrix([[0, 1]])
I2 = sp.eye(2)

# 1. Gains under the problem's convention (A + BK, A + LC)
pc = sp.Poly((s * I2 - A - B * sp.Matrix([[k1, k2]])).det(), s)
sol_k = sp.solve([pc.coeff_monomial(s) - 6, pc.coeff_monomial(1) - 25], [k1, k2], dict=True)[0]
K = sp.Matrix([[sol_k[k1], sol_k[k2]]])
c.check("K_equals_[70/3,-50/3]", K == sp.Matrix([[R(70, 3), R(-50, 3)]]), f"K = {K}")
po = sp.Poly((s * I2 - A - sp.Matrix([[l1], [l2]]) * Cm).det(), s)
sol_l = sp.solve([po.coeff_monomial(s) - 12, po.coeff_monomial(1) - 100], [l1, l2], dict=True)[0]
L = sp.Matrix([[sol_l[l1]], [sol_l[l2]]])
c.check("L_equals_[-89,-11]", L == sp.Matrix([[-89], [-11]]), f"L = {L}")
c.check("A+BK_poly", sp.expand((s * I2 - A - B * K).det() - (s**2 + 6 * s + 25)) == 0)
c.check("A+LC_poly", sp.expand((s * I2 - A - L * Cm).det() - (s**2 + 12 * s + 100)) == 0)

# Negative control: the opposite-sign gains do not place the poles under the stated convention
Kw, Lw = -K, -L
c.check("neg_flipped_K_unstable",
        sp.expand((s * I2 - A - B * Kw).det() - (s**2 - 4 * s - 25)) == 0)
c.check("neg_flipped_L_unstable",
        sp.expand((s * I2 - A - Lw * Cm).det() - (s**2 - 10 * s - 100)) == 0)

# 2. Controller, loop, S, T derived from the state-space controller
Actrl = A + B * K + L * Cm
Cu = sp.factor((K * (s * I2 - Actrl).inv() * (-L))[0, 0])  # u = Cu y
Cs = sp.factor(-Cu)  # u = -C(s) y
P = sp.factor((Cm * (s * I2 - A).inv() * B)[0, 0])
Lp = sp.factor(P * Cs)
S = sp.factor(1 / (1 + Lp))
T = sp.factor(Lp / (1 + Lp))
C_claim = 40 * (125 - 142 * s) / (3 * s**2 + 51 * s + 6220)
L_claim = 20 * (2 * s + 3) * (125 - 142 * s) / (s * (s + 1) * (3 * s**2 + 51 * s + 6220))
S_claim = s * (s + 1) * (3 * s**2 + 51 * s + 6220) / (3 * (s**2 + 6 * s + 25) * (s**2 + 12 * s + 100))
T_claim = 20 * (2 * s + 3) * (125 - 142 * s) / (3 * (s**2 + 6 * s + 25) * (s**2 + 12 * s + 100))
c.check("plant_P", sp.simplify(P - (2 * s + 3) / (2 * s * (s + 1))) == 0, f"P = {P}")
c.check("controller_C", sp.simplify(Cs - C_claim) == 0, f"C = {Cs}")
c.check("loop_L", sp.simplify(Lp - L_claim) == 0, f"L = {Lp}")
c.check("sensitivity_S", sp.simplify(S - S_claim) == 0, f"S = {S}")
c.check("complementary_T", sp.simplify(T - T_claim) == 0, f"T = {T}")
c.check("S_plus_T_is_1", sp.simplify(S_claim + T_claim - 1) == 0)
c.check("T0_equals_1", T_claim.subs(s, 0) == 1, f"T(0) = {T_claim.subs(s, 0)}")
c.check("controller_rhp_zero_125/142", sp.solve(sp.numer(sp.together(C_claim)), s) == [R(125, 142)])
num1L = sp.Poly(sp.numer(sp.together(1 + L_claim)), s)
target = sp.Poly(3 * (s**2 + 6 * s + 25) * (s**2 + 12 * s + 100), s)
c.check("1+L_numerator_is_closed_loop_poly", sp.expand(num1L.as_expr() - target.as_expr()) == 0)
# Negative control: the opposite-sign loop gives an unstable return difference
num_bad = sp.Poly(sp.numer(sp.together(1 - L_claim)), s)
c.check("neg_flipped_loop_unstable",
        bool(np.max(np.real(np.roots([float(x) for x in num_bad.all_coeffs()]))) > 0))

# 3. Closed loop (x, xhat) nominal and with 1.02 B in the plant
An = np.array(A.tolist(), dtype=float)
Bn = np.array(B.tolist(), dtype=float)
Cn = np.array(Cm.tolist(), dtype=float)
Kn = np.array(K.tolist(), dtype=float)
Ln = np.array(L.tolist(), dtype=float)


def acl(gain):
    return np.block([[An, gain * Bn @ Kn], [-Ln @ Cn, An + Bn @ Kn + Ln @ Cn]])


e_nom = la.eigvals(acl(1.0))
exp_nom = np.array([-3 + 4j, -3 - 4j, -6 + 8j, -6 - 8j])
c.check("nominal_eigs", bool(max(min(abs(e - exp_nom)) for e in e_nom) < 1e-9), f"{e_nom}")
e_p = la.eigvals(acl(1.02))
exp_p = np.array([-2.0958 + 6.5285j, -2.0958 - 6.5285j, -6.9042 + 2.5637j, -6.9042 - 2.5637j])
c.check("perturbed_eigs", bool(max(min(abs(e - exp_p)) for e in e_p) < 2e-4), f"{e_p}")
dom = e_p[np.argmax(e_p.real)]
zeta = -dom.real / abs(dom)
c.check("perturbed_damping_0.306", bool(abs(zeta - 0.306) < 1e-3), f"zeta = {zeta:.4f}")
# Instability threshold of the gain factor (bisection on max real part)
lo, hi = 1.02, 1.2
c.check("unstable_at_1.2", bool(np.max(la.eigvals(acl(hi)).real) > 0))
for _ in range(60):
    mid = 0.5 * (lo + hi)
    if np.max(la.eigvals(acl(mid)).real) < 0:
        lo = mid
    else:
        hi = mid
c.check("gain_margin_factor_about_1.05", bool(abs(lo - 1.0497) < 5e-4), f"k* = {lo:.5f}")

# 4. Peaks of S and T on a frequency grid
fS = sp.lambdify(s, S_claim, "numpy")
fT = sp.lambdify(s, T_claim, "numpy")
w = np.logspace(-2, 3, 200001)
aS, aT = np.abs(fS(1j * w)), np.abs(fT(1j * w))
Ms, wS, Mt = aS.max(), w[aS.argmax()], aT.max()
c.check("Ms_21.12", bool(abs(Ms - 21.12) < 0.01), f"Ms = {Ms:.4f}")
c.check("Ms_frequency_6.91", bool(abs(wS - 6.91) < 0.01), f"w = {wS:.4f}")
c.check("Mt_20.12", bool(abs(Mt - 20.12) < 0.01), f"Mt = {Mt:.4f}")
c.check("1/Ms_below_5pct", bool(1 / Ms < 0.05), f"1/Ms = {1 / Ms:.4f}")

# 5. A-priori predictor: near pole-zero cancellation (zero -3/2 near pole -1), small det Wr
Wr = sp.Matrix.hstack(B, A * B)
c.check("det_Wr_is_a(a-1)=0.75", sp.simplify(sp.Abs(Wr.det()) - R(3, 4)) == 0, f"det Wr = {Wr.det()}")

c.finish()
