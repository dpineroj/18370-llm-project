"""Verify 1.45.medium: G(s) = 1/(J_t s^2 - m g l), poles +-sqrt(mgl/J_t), no finite zeros, relative degree 2."""

import pathlib
import sys

import control
import numpy as np
import sympy as sp
from scipy import signal
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.45.medium")

s = sp.symbols("s")
m, g, l, J = sp.symbols("m g l J_t", positive=True)
A = sp.Matrix([[0, 1], [m * g * l / J, 0]])
B = sp.Matrix([0, 1 / J])
C = sp.Matrix([[1, 0]])
G_claim = 1 / (J * s**2 - m * g * l)

# ---- 1. Exact symbolic C (sI-A)^{-1} B via adjugate/determinant (different from claim's derivation)
G_sym = sp.simplify((C * (s * sp.eye(2) - A).adjugate() * B)[0, 0] / (s * sp.eye(2) - A).det())
c.check("symbolic C(sI-A)^-1 B equals claimed 1/(J_t s^2 - mgl)", sp.simplify(G_sym - G_claim) == 0,
        f"G_sym = {sp.factor(G_sym)}")
c.check("second claimed form (1/J_t)/(s^2 - mgl/J_t) equals the first",
        sp.simplify(G_claim - (1 / J) / (s**2 - m * g * l / J)) == 0, "")

# ---- 2. Transfer function from the ODE directly: J y'' = mgl y + u (Laplace, zero ICs)
Y, U = sp.symbols("Y U")
sol = sp.solve(sp.Eq(J * s**2 * Y, m * g * l * Y + U), Y)[0]
c.check("Laplace of second-order ODE J y''= mgl y + u gives Y/U = claim", sp.simplify(sol / U - G_claim) == 0,
        f"{sol / U}")

# ---- 3. Random numeric instances: control.ss2tf, scipy.ss2tf, dense frequency grid
rng = np.random.default_rng(45)
max_rel = 0.0
pole_ok = True
zero_ok = True
w = np.logspace(-3, 3, 100_000)
for k in range(200):
    if k < 20:  # edge cases: extreme parameter ratios
        mv, gv, lv, Jv = 10.0 ** rng.uniform(-4, 4, 4)
    else:
        mv, gv, lv, Jv = rng.uniform(0.05, 5, 4)
    An = np.array([[0, 1], [mv * gv * lv / Jv, 0]])
    Bn = np.array([[0], [1 / Jv]])
    Cn = np.array([[1, 0]])
    Dn = np.array([[0]])
    sysd = control.ss(An, Bn, Cn, Dn)
    # dense grid of the state-space frequency response (direct linear solve at each s=jw)
    ww = w if k < 5 else w[::100]
    # Batched independent solves preserve every sample without Python-loop overhead.
    matrices = 1j * ww[:, None, None] * np.eye(2) - An
    rhs = np.broadcast_to(Bn, (len(ww), 2, 1))
    Hss = (Cn @ np.linalg.solve(matrices, rhs))[:, 0, 0]
    Hcl = 1 / (Jv * (1j * ww) ** 2 - mv * gv * lv)
    max_rel = max(max_rel, np.max(np.abs(Hss - Hcl) / np.abs(Hcl)))
    p = np.sort(np.linalg.eigvals(An).real)
    pc = np.sqrt(mv * gv * lv / Jv)
    pole_ok &= np.allclose(p, [-pc, pc], rtol=1e-8)
    zs = control.zeros(sysd)
    zero_ok &= len(zs) == 0
c.check("200 random instances (20 with params spanning 1e-4..1e4): state-space freq response == claim "
        "(1e5-point grid on 5 instances)", max_rel < 1e-8, f"max rel err = {max_rel:.2e}")
c.check("eigenvalues of A equal +-sqrt(mgl/J_t) for all random instances", pole_ok, "")
c.check("control.zeros reports no finite transmission zeros for all instances", zero_ok, "")

num, den = signal.ss2tf(np.array([[0, 1], [2.0, 0]]), np.array([[0], [0.5]]), np.array([[1, 0]]), np.array([[0]]))
# mgl/J = 2, J = 2 => mgl = 4 => claim 1/(2 s^2 - 4) = 0.5/(s^2 - 2)
num = np.atleast_1d(num[0])
num = np.concatenate([np.zeros(3 - len(num)), num])
c.check("scipy.ss2tf (J=2, mgl=4) gives num=[0,0,0.5], den=[1,0,-2] (abs tol 1e-12)",
        np.allclose(num, [0, 0, 0.5], atol=1e-12) and np.allclose(den, [1, 0, -2], atol=1e-12),
        f"num={num}, den={den}")

# ---- 4. Relative degree 2: CB = 0, CAB != 0 (Markov parameters)
c.check("Markov parameter CB = 0 (relative degree > 1)", sp.simplify((C * B)[0]) == 0, f"{(C * B)[0]}")
c.check("Markov parameter CAB = 1/J_t != 0 (relative degree exactly 2)",
        sp.simplify((C * A * B)[0] - 1 / J) == 0, f"{(C * A * B)[0]}")
num_c, den_c = sp.fraction(sp.together(G_sym))
c.check("degree(den) - degree(num) = 2 and numerator is constant (no finite zeros)",
        sp.degree(den_c, s) - sp.degree(num_c, s) == 2 and sp.degree(num_c, s) == 0,
        f"num={num_c}, den={den_c}")

# ---- 5. Time-domain: impulse response y(t) = sinh(a t)/(J a), a = sqrt(mgl/J)
mv, gv, lv, Jv = 0.7, 9.81, 0.4, 0.3
a = np.sqrt(mv * gv * lv / Jv)
tt = np.linspace(0, 1.0, 2001)
# impulse u = delta => x(0+) = B
simr = solve_ivp(lambda t, X: [X[1], (mv * gv * lv / Jv) * X[0]], (0, 1.0), [0.0, 1 / Jv], t_eval=tt,
                 rtol=1e-12, atol=1e-14)
y_exact = np.sinh(a * tt) / (Jv * a)
c.check("simulated impulse response matches inverse Laplace of claim, sinh(at)/(J a)",
        np.max(np.abs(simr.y[0] - y_exact)) / np.max(np.abs(y_exact)) < 1e-8,
        f"rel err = {np.max(np.abs(simr.y[0] - y_exact)) / np.max(np.abs(y_exact)):.2e}")
c.check("impulse response grows unboundedly (RHP pole => unstable)", y_exact[-1] > 10 * y_exact[200] > 0,
        f"y(0.1)={y_exact[200]:.3g}, y(1)={y_exact[-1]:.3g}")

# ---- 6. Limiting cases
# (a) g -> 0 (or l -> 0): pendulum becomes pure inertia, G -> 1/(J s^2)
c.check("limit g->0 gives double integrator 1/(J_t s^2)", sp.simplify(sp.limit(G_claim, g, 0) - 1 / (J * s**2)) == 0, "")
# (b) s -> infinity: G ~ 1/(J s^2) (high-frequency, inertia-dominated)
c.check("limit s->oo of s^2 G(s) = 1/J_t", sp.simplify(sp.limit(s**2 * G_claim, s, sp.oo) - 1 / J) == 0, "")
# (c) DC gain G(0) = -1/(mgl): static torque balance mgl*theta + tau = 0 with gravity destabilizing
c.check("DC gain G(0) = -1/(mgl) (sign: gravity torque opposes, unstable static balance)",
        sp.simplify(G_claim.subs(s, 0) + 1 / (m * g * l)) == 0, f"{G_claim.subs(s, 0)}")

# ---- 7. Units: theta [rad] per torque [N m]; J s^2 has units kg m^2 / s^2 = N m, mgl has N m
units = {"kg": sp.Symbol("kg"), "m": sp.Symbol("meter"), "sec": sp.Symbol("sec")}
Jun = units["kg"] * units["m"] ** 2
mglun = units["kg"] * (units["m"] / units["sec"] ** 2) * units["m"]
sun = 1 / units["sec"]
c.check("units: J_t s^2 and m g l both have units of N m (denominator dimensionally consistent)",
        sp.simplify(Jun * sun**2 / mglun) == 1, f"[J s^2]/[mgl] = {sp.simplify(Jun * sun**2 / mglun)}")

c.finish()
