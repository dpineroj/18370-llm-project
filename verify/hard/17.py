"""Verify 1.17.hard: Stable, stabilizing controller for P(s) = (s-1)(s^2+s+1)/((s-2)(s-3)(s+1)^2).

Checks:
- Parity Interlacing Property (PIP) verification:
  Real zeros in RHP: s = 1.
  Real poles in RHP: s = 2, s = 3 (count = 2, even).
  Plant satisfies PIP, guaranteeing existence of a stable stabilizing controller.
- Proper rational controller C(s) = (35/6)*(s + 1)^2 / (s^2 + s + 1):
  * Controller is proper rational (deg num = 2, deg den = 2).
  * Controller is open-loop STABLE (roots of s^2 + s + 1 are -0.5 +- j*sqrt(3)/2 in OLHP).
- Closed-loop internal stability:
  * All four Gang of Four transfer functions (S, T, PS, CS) are proper and have all poles in OLHP.
  * Loop 1 + P*C has roots at s = -1/2 and s = -1/3.
  * Plant/controller cancellations: (s+1)^2 is stable, (s^2+s+1) is stable.
- Dual ODE simulation of closed-loop step response (RK45 vs Radau) at rtol=1e-10, atol=1e-12.
- Negative controls: rejecting unstable or non-stabilizing controllers.
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as signal
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.17.hard")

s = sp.Symbol("s")

# --- 1. Plant Analysis and Parity Interlacing Property ---
Np = (s - 1) * (s**2 + s + 1)
Dp = (s - 2) * (s - 3) * (s + 1) ** 2
P = Np / Dp

# Zeros and poles of P
zeros_P = [complex(z) for z in sp.Poly(Np, s).all_roots()]
poles_P = [complex(p) for p in sp.Poly(Dp, s).all_roots()]

# Real RHP zeros
rhp_real_zeros = [z.real for z in zeros_P if abs(z.imag) < 1e-10 and z.real >= 0]
rhp_real_poles = [p.real for p in poles_P if abs(p.imag) < 1e-10 and p.real >= 0]

c.check("Plant has real RHP zero at s = 1.0", (len(rhp_real_zeros) == 1) and (abs(rhp_real_zeros[0] - 1.0) < 1e-10), f"zeros = {rhp_real_zeros}")
c.check("Plant has real RHP poles at s = 2.0 and s = 3.0", (len(rhp_real_poles) == 2) and (set(round(p, 1) for p in rhp_real_poles) == {2.0, 3.0}), f"poles = {rhp_real_poles}")

# Count real poles to the right of z = 1 in (1, oo):
poles_right_of_z = [p for p in rhp_real_poles if p > 1.0]
c.check("Number of real RHP poles to the right of z=1 is even (PIP satisfied)", len(poles_right_of_z) % 2 == 0, f"count = {len(poles_right_of_z)}")


# --- 2. Controller Synthesis and Properties ---
# C(s) = (35/6)*(s + 1)^2 / (s^2 + s + 1)
Nc = sp.Rational(35, 6) * (s + 1) ** 2
Dc = s**2 + s + 1
C = Nc / Dc

# Controller properness
deg_Nc = sp.degree(sp.poly(Nc, s), s)
deg_Dc = sp.degree(sp.poly(Dc, s), s)
c.check("Controller C(s) is proper rational (deg_Nc <= deg_Dc)", deg_Nc <= deg_Dc, f"deg_Nc={deg_Nc}, deg_Dc={deg_Dc}")

# Controller stability
poles_C = [complex(p) for p in sp.Poly(Dc, s).all_roots()]
re_poles_C = [p.real for p in poles_C]
c.check("Controller C(s) is open-loop STABLE (all poles have Re(s) < 0)", all(r < 0 for r in re_poles_C), f"Re(poles) = {re_poles_C}")


# --- 3. Closed-Loop Internal Stability (Gang of Four) ---
# Sensitivity S = 1 / (1 + P*C)
# 1 + P*C = 1 + [ (s-1)(s^2+s+1) / ((s-2)(s-3)(s+1)^2) ] * [ (35/6)(s+1)^2 / (s^2+s+1) ]
# = 1 + (35/6)(s-1) / ((s-2)(s-3))
# = [ 6(s-2)(s-3) + 35(s-1) ] / [ 6(s-2)(s-3) ]
# = [ 6(s^2 - 5s + 6) + 35s - 35 ] / [ 6(s-2)(s-3) ]
# = [ 6s^2 + 5s + 1 ] / [ 6(s-2)(s-3) ]
# = [ (2s + 1)(3s + 1) ] / [ 6(s-2)(s-3) ]
# = 6(s + 1/2)(s + 1/3) / [ 6(s-2)(s-3) ]

# Closed-loop polynomial for uncancelled loop:
cl_poly = 6 * s**2 + 5 * s + 1
roots_cl = [complex(r) for r in sp.Poly(cl_poly, s).all_roots()]
re_roots_cl = [r.real for r in roots_cl]
c.check("Uncancelled closed-loop poles are at s = -1/2 and s = -1/3 in OLHP", all(r < 0 for r in re_roots_cl), f"roots = {roots_cl}")

# Check cancelled pole-zero pairs:
# Plant pole cancelled: (s + 1)^2 => root at s = -1 (strictly stable)
# Plant zero cancelled: (s^2 + s + 1) => roots at -0.5 +- j*sqrt(3)/2 (strictly stable)
cancelled_pole_roots = [complex(r) for r in sp.Poly((s + 1) ** 2, s).all_roots()]
cancelled_zero_roots = [complex(r) for r in sp.Poly(s**2 + s + 1, s).all_roots()]
c.check("Cancelled plant poles at s = -1 are strictly stable",
        all(r.real < 0 for r in cancelled_pole_roots), "Stable cancellation")
c.check("Cancelled plant zeros at s = -0.5 +- 0.866j are strictly stable",
        all(r.real < 0 for r in cancelled_zero_roots), "Stable cancellation")

# Check all 4 Gang of Four transfer functions are stable
# S(s) = (s-2)(s-3) / [ (s + 1/2)(s + 1/3) ]
# T(s) = (35/6)(s-1) / [ (s + 1/2)(s + 1/3) ]
# PS(s) = (s-1)(s^2+s+1) / [ (s+1)^2 (s + 1/2)(s + 1/3) ]
# CS(s) = (35/6)(s-2)(s-3)(s+1)^2 / [ (s^2+s+1)(s + 1/2)(s + 1/3) ]
S_tf = sp.cancel(1 / (1 + P * C))
T_tf = sp.cancel(P * C / (1 + P * C))
PS_tf = sp.cancel(P / (1 + P * C))
CS_tf = sp.cancel(C / (1 + P * C))

for name, tf in [("S", S_tf), ("T", T_tf), ("PS", PS_tf), ("CS", CS_tf)]:
    den = sp.Poly(sp.denom(tf), s)
    roots_den = [complex(r) for r in den.all_roots()]
    c.check(f"Gang of Four transfer function {name}(s) has all poles in OLHP", all(r.real < 0 for r in roots_den), f"max Re(p) = {max(r.real for r in roots_den):.4f}")


# --- 4. ODE Simulation of Closed-Loop System ---
# Closed-loop tracking transfer function T(s) = (35/6)(s - 1) / (s^2 + (5/6)s + 1/6)
num_T = [35.0 / 6.0, -35.0 / 6.0]
den_T = [1.0, 5.0 / 6.0, 1.0 / 6.0]

A_cl, B_cl, C_cl, D_cl = signal.tf2ss(num_T, den_T)


def ode_cl(t, x):
    return A_cl @ x + B_cl.flatten() * 1.0


t_span = (0.0, 30.0)
t_eval = np.linspace(0.0, 30.0, 1001)
x0 = np.zeros(A_cl.shape[0])

sol_rk = integrate.solve_ivp(ode_cl, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_cl, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("Dual ODE solvers (RK45 vs Radau) agree on step response", diff_ode < 1e-8, f"max_diff = {diff_ode:.2e}")

# Steady-state tracking: T(0) = (-35/6) / (1/6) = -35
y_ss = float((C_cl @ sol_rad.y[:, -1] + D_cl.flatten() * 1.0)[0])
c.check("Step response settles to theoretical steady state T(0) = -35.0", abs(y_ss - (-35.0)) < 0.01, f"y_ss = {y_ss:.4f}")


# --- 5. Negative Controls ---
# Destabilizing controller: C_destab = 1.0 (constant unit gain)
L_destab = sp.cancel(1 + P * 1.0)
roots_destab = [complex(r) for r in sp.Poly(sp.denom(1 / L_destab), s).all_roots()]
c.check("Negative control: Simple unity gain C=1 fails to stabilize plant", any(r.real > 0 for r in roots_destab), "Unstable poles detected")

# Unstable controller: C_unstab = 1 / (s - 1)
C_unstab_den = s - 1
C_unstab_poles = [complex(r) for r in sp.Poly(C_unstab_den, s).all_roots()]
c.check("Negative control: Controller with RHP pole at s = 1 is flagged as unstable",
        any(r.real > 0 for r in C_unstab_poles), "Correctly identified")

c.finish()
