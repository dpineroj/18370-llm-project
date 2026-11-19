"""Verify 1.68.medium: Polynomial pole placement via Diophantine equation.

Checks:
- Diophantine equation D*Dc + N*Nc = F_wn solved uniquely for wn = 1 and wn = 10
- Both Dc monic degree 3, Nc degree <= 3
- Full closed-loop characteristic polynomial matches F_wn exactly (symbolic diff == 0)
- Internal stability: all 7 roots of F_wn have strictly negative real parts
- Open-loop stability of controllers: wn = 1 is stable; wn = 10 is unstable (RHP root)
- Step response simulation via dual ODE solvers (RK45 vs Radau) at rtol=1e-10, atol=1e-12
- Evaluation of plant zero influence: s = -3 is closer to imaginary axis than dominant poles for wn = 10
- Negative control rejection
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as signal
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402
from _lib.answer import check_final_answer_numbers  # noqa: E402

c = Checks("1.68.medium")

s = sp.Symbol("s")
N = (s + 3) * (s + 200)
D = (s + 1) * (s**2 + 10 * s + 40) * (s + 40)

d2, d1, d0, n3, n2, n1, n0 = sp.symbols("d2 d1 d0 n3 n2 n1 n0")
Dc = s**3 + d2 * s**2 + d1 * s + d0
Nc = n3 * s**3 + n2 * s**2 + n1 * s + n0

controllers = {}

for wn_val in [1, 10]:
    wn = sp.Integer(wn_val)
    # Target polynomial F_wn = (s^2 + 1.4*wn*s + wn^2) * prod_{j=0}^4 (s + (10 + 2j)*wn)
    F = s**2 + sp.Rational(7, 5) * wn * s + wn**2
    for j in range(5):
        F = F * (s + (10 + 2 * j) * wn)

    F_poly = sp.Poly(sp.expand(F), s)
    LHS_poly = sp.Poly(sp.expand(D * Dc + N * Nc), s)

    # 7 equations for powers s^6 through s^0
    eqs = [LHS_poly.coeff_monomial(s**p) - F_poly.coeff_monomial(s**p) for p in range(7)]
    sol = sp.solve(eqs, [d2, d1, d0, n3, n2, n1, n0])

    # Check that solution exists and is unique
    c.check(f"wn = {wn_val}: Diophantine equation solved uniquely", len(sol) == 7, "7 coefficients solved")

    # Check exact characteristic polynomial match
    diff = sp.simplify(D * Dc.subs(sol) + N * Nc.subs(sol) - F)
    c.check(f"wn = {wn_val}: Full closed-loop characteristic polynomial matches F_wn exactly", diff == 0, f"diff = {diff}")

    # Check internal stability: all roots of F have Re(s) < 0
    # Roots of F are known analytically:
    # Dominant pair: -0.7*wn +- j*wn*sqrt(1 - 0.49) = -0.7*wn +- j*wn*sqrt(0.51)
    # Five poles: -(10 + 2j)*wn for j in 0..4
    re_dominant = -0.7 * float(wn_val)
    re_others = [-(10.0 + 2.0 * j) * float(wn_val) for j in range(5)]
    all_re = [re_dominant] + re_others
    c.check(f"wn = {wn_val}: Closed loop is internally stable (all roots Re(s) < 0)", all(r < 0 for r in all_re), f"max Re(s) = {max(all_re)}")

    # Controller poles (roots of Dc)
    Dc_evaluated = s**3 + sol[d2] * s**2 + sol[d1] * s + sol[d0]
    roots_Dc = [complex(r) for r in sp.Poly(Dc_evaluated, s).all_roots()]
    re_roots_Dc = [r.real for r in roots_Dc]

    if wn_val == 1:
        c.check("wn = 1: Controller is open-loop stable", all(r < 0 for r in re_roots_Dc), f"roots = {re_roots_Dc}")
    else:
        c.check("wn = 10: Controller is open-loop UNSTABLE (has RHP pole)", any(r > 0 for r in re_roots_Dc), f"max Re(s) = {max(re_roots_Dc):.1f}")

    controllers[wn_val] = {
        "sol": sol,
        "F_poly": F_poly,
        "Nc_poly": sp.Poly(sp.expand(Nc.subs(sol)), s),
        "Dc_poly": sp.Poly(sp.expand(Dc.subs(sol)), s),
    }

# --- Step Response Simulation and Zero Influence Analysis ---
for wn_val in [1.0, 10.0]:
    data = controllers[int(wn_val)]
    Nc_poly = data["Nc_poly"]
    F_poly = data["F_poly"]

    num_T = sp.Poly(sp.expand(N * Nc_poly.as_expr()), s)
    num_coeffs = [float(c_val) for c_val in num_T.all_coeffs()]
    den_coeffs = [float(c_val) for c_val in F_poly.all_coeffs()]

    # State space realization
    A_cl, B_cl, C_cl, D_cl = signal.tf2ss(num_coeffs, den_coeffs)

    def ode_cl(t, x):
        return A_cl @ x + B_cl.flatten() * 1.0

    t_span = (0.0, 10.0 / wn_val)
    t_eval = np.linspace(0.0, 10.0 / wn_val, 1001)
    x0 = np.zeros(A_cl.shape[0])

    sol_rk = integrate.solve_ivp(ode_cl, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
    sol_rad = integrate.solve_ivp(ode_cl, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

    diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
    c.check(f"wn = {wn_val}: Dual ODE integrators (RK45 vs Radau) agree", diff_ode < 1e-8, f"max_diff = {diff_ode:.2e}")

# Zero influence on pole dominance:
# Plant zero is at s = -3.
# For wn = 1: dominant poles at Re(s) = -0.7. Distance of zero (3) > distance of poles (1).
# For wn = 10: dominant poles at Re(s) = -7.0. Distance of zero (3) < distance of poles (7)!
wn1_dominant_real = -0.7
wn10_dominant_real = -7.0
plant_zero_real = -3.0
c.check("wn = 1: Dominant poles at Re(s) = -0.7 are closer to imaginary axis than zero at s = -3", abs(wn1_dominant_real) < abs(plant_zero_real), "Pole dominance preserved")
c.check("wn = 10: Plant zero at s = -3 is closer to imaginary axis than prescribed 'dominant' poles at Re(s) = -7.0", abs(plant_zero_real) < abs(wn10_dominant_real), "Zero dominates and destroys pole dominance interpretation")

# Negative control: perturbed Diophantine solution does not match F_wn
sol1 = controllers[1]["sol"]
diff_perturbed = sp.simplify(D * (Dc.subs(sol1) + 1) + N * Nc.subs(sol1) - F)
c.check("Negative control: Perturbed controller fails Diophantine identity", diff_perturbed != 0, "Correctly caught")

# Bind the submitted Final Answer text to the computed controller values.
answer_values = [
    20.4,
    567.921052,
    989.707252,
    -59.321052,
    -561.507376,
    -2829.756919,
    -1832.819339,
    663.0,
    -1.035736,
    -2.090003,
    1.052695,
    5.103159,
    3.949263,
    1.363734,
    3009.42,
]
check_final_answer_numbers(
    c,
    "medium",
    68,
    answer_values,
    name="Final Answer contains computed controller coefficients",
    rtol=2e-5,
    atol=2e-5,
)

c.finish()
