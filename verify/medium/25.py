"""Verify 1.25.medium: V = m qd^2/2 + k q^2/2, Vdot = -c qd^2 <= 0, largest invariant set in {qd=0} is {0} => GAS (LaSalle)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.25.medium")
rng = np.random.default_rng(2025)

# ---------------------------------------------------------------- symbolic
m, cc, k = sp.symbols("m c k", positive=True)
x1, x2 = sp.symbols("x1 x2", real=True)
f = sp.Matrix([x2, -(k / m) * x1 - (cc / m) * x2])
V = sp.Rational(1, 2) * m * x2**2 + sp.Rational(1, 2) * k * x1**2
grad = sp.Matrix([[sp.diff(V, x1), sp.diff(V, x2)]])
Vdot = sp.simplify((grad * f)[0])
c.check("Vdot = -c*x2^2 (symbolic, chain rule from state eqs)",
        sp.simplify(Vdot + cc * x2**2) == 0, f"Vdot = {Vdot}")

# Positive definiteness: Hessian of V
H = sp.hessian(V, (x1, x2))
eigs = list(H.eigenvals().keys())
c.check("Hessian of V has eigenvalues {k, m} (both >0 => PD, radially unbounded)",
        set(sp.simplify(e) for e in eigs) == {k, m}, f"eigs={eigs}")

# Bounds 1/2 min(m,k)|x|^2 <= V <= 1/2 max(m,k)|x|^2 on random samples
viol = 0
for _ in range(2000):
    mm, kk = 10 ** rng.uniform(-3, 3, size=2)
    xx = rng.normal(size=2) * 10 ** rng.uniform(-3, 3)
    Vv = 0.5 * mm * xx[1] ** 2 + 0.5 * kk * xx[0] ** 2
    n2 = xx @ xx
    if not (0.5 * min(mm, kk) * n2 * (1 - 1e-12) <= Vv <= 0.5 * max(mm, kk) * n2 * (1 + 1e-12)):
        viol += 1
c.check("quadratic sandwich bounds on V hold on 2000 random (m,k,x)", viol == 0, f"violations={viol}")

# Largest invariant set: on S = {x2 = 0}, x2dot must vanish identically
sol = sp.solve(sp.Eq(f[1].subs(x2, 0), 0), x1)
c.check("on {x2=0}, x2dot=0 forces x1=0 (only invariant point is origin)",
        sol == [0], f"solutions x1 = {sol}")

# Higher Lie derivatives: invariance in S requires x2, x2', x2'', ... = 0; rank argument
L0 = x2
L1 = (sp.Matrix([[sp.diff(L0, x1), sp.diff(L0, x2)]]) * f)[0]
Jac = sp.Matrix([[sp.diff(L0, x1), sp.diff(L0, x2)], [sp.diff(L1, x1), sp.diff(L1, x2)]])
c.check("observability-type rank: (x2, x2dot) linear map has full rank 2 (so S contains no nonzero trajectory)",
        sp.simplify(Jac.det()) != 0, f"det = {sp.simplify(Jac.det())}")

# Equilibrium uniqueness
eq = sp.solve(list(f), [x1, x2], dict=True)
c.check("unique equilibrium at origin", eq == [{x1: 0, x2: 0}], f"{eq}")

# ---------------------------------------------------------------- numeric
def Amat(mm, c_, kk):
    return np.array([[0.0, 1.0], [-kk / mm, -c_ / mm]])

# eigenvalues Hurwitz (independent of Lyapunov reasoning), random biased to edges
bad = 0
worst = -np.inf
for _ in range(1000):
    mm, c_, kk = 10 ** rng.uniform(-4, 4, size=3)
    ev = np.linalg.eigvals(Amat(mm, c_, kk))
    worst = max(worst, ev.real.max())
    if ev.real.max() >= 0:
        bad += 1
c.check("A Hurwitz for 1000 random (m,c,k)>0 spanning 8 decades", bad == 0, f"max Re = {worst:.3e}")

# Simulation with exact matrix exponential: V nonincreasing, x -> 0, Vdot matches -c x2^2
t = np.linspace(0, 1, 4001)
mono_bad = 0
conv_bad = 0
vdot_err = 0.0
for trial in range(40):
    mm, c_, kk = 10 ** rng.uniform(-1, 1, size=3)
    A = Amat(mm, c_, kk)
    # time to decay: use slowest mode
    lam = np.linalg.eigvals(A).real.max()
    T = 40.0 / abs(lam)
    tt = t * T
    dt = tt[1] - tt[0]
    Phi = expm(A * dt)
    x = np.zeros((len(tt), 2))
    x[0] = rng.normal(size=2) * 3
    for i in range(1, len(tt)):
        x[i] = Phi @ x[i - 1]
    Vt = 0.5 * mm * x[:, 1] ** 2 + 0.5 * kk * x[:, 0] ** 2
    if np.any(np.diff(Vt) > 1e-12 * Vt[0]):
        mono_bad += 1
    if Vt[-1] > 1e-12 * Vt[0]:
        conv_bad += 1
    # numeric derivative of V vs -c x2^2 on a short, finely resolved horizon
    Tf = 5.0 / np.abs(np.linalg.eigvals(A)).max()
    tf = np.linspace(0, Tf, 20001)
    dtf = tf[1] - tf[0]
    Phf = expm(A * dtf)
    xf = np.zeros((len(tf), 2))
    xf[0] = x[0]
    for i in range(1, len(tf)):
        xf[i] = Phf @ xf[i - 1]
    Vf = 0.5 * mm * xf[:, 1] ** 2 + 0.5 * kk * xf[:, 0] ** 2
    dV = np.gradient(Vf, dtf)
    ref = -c_ * xf[:, 1] ** 2
    scale = c_ * np.max(xf[:, 1] ** 2) + 1e-30
    vdot_err = max(vdot_err, np.max(np.abs(dV[5:-5] - ref[5:-5])) / scale)
c.check("simulated V(t) nonincreasing (40 random systems)", mono_bad == 0, f"bad={mono_bad}")
c.check("simulated state converges to 0 (V(T)/V(0) < 1e-12)", conv_bad == 0, f"bad={conv_bad}")
c.check("numerical dV/dt along trajectories matches -c*x2^2", vdot_err < 1e-3, f"rel err={vdot_err:.2e}")

# Trajectory starting on the q-axis (where Vdot = 0) immediately leaves it
leave_bad = 0
for _ in range(200):
    mm, c_, kk = 10 ** rng.uniform(-2, 2, size=3)
    q0 = rng.uniform(-5, 5)
    if abs(q0) < 1e-3:
        q0 = 1.0
    x2dot = (Amat(mm, c_, kk) @ np.array([q0, 0.0]))[1]
    if x2dot == 0:
        leave_bad += 1
c.check("from (q0,0), q0!=0, x2dot != 0 so trajectory leaves S", leave_bad == 0, f"bad={leave_bad}")

# Step 3 epsilon-delta: ||x0||<delta => ||x(t)||<=eps for all t
ed_bad = 0
for _ in range(100):
    mm, c_, kk = 10 ** rng.uniform(-2, 2, size=3)
    eps = 10 ** rng.uniform(-2, 1)
    r = 0.5 * min(mm, kk) * eps**2
    delta = np.sqrt(2 * r / max(mm, kk))
    ang = rng.uniform(0, 2 * np.pi)
    x0 = 0.999 * delta * np.array([np.cos(ang), np.sin(ang)])
    A = Amat(mm, c_, kk)
    lam = abs(np.linalg.eigvals(A).real.max())
    tt = np.linspace(0, 10 / lam, 2001)
    Phi = expm(A * (tt[1] - tt[0]))
    x = x0.copy()
    mx = np.linalg.norm(x)
    for _i in range(len(tt) - 1):
        x = Phi @ x
        mx = max(mx, np.linalg.norm(x))
    if mx > eps * (1 + 1e-9):
        ed_bad += 1
c.check("epsilon-delta choice of Step 3 keeps trajectories in eps-ball (100 trials)", ed_bad == 0, f"bad={ed_bad}")

# ---------------------------------------------------------------- limiting cases
# c = 0: Vdot = 0 identically, V conserved, no convergence -> c>0 essential
Vdot_c0 = sp.simplify(Vdot.subs(cc, 0))
A0 = Amat(1.0, 0.0, 2.0)
x0 = np.array([1.0, 0.0])
xT = expm(A0 * 37.3) @ x0
VT = 0.5 * xT[1] ** 2 + 0.5 * 2.0 * xT[0] ** 2
c.check("limit c=0: Vdot==0 and V conserved (no asymptotic stability)",
        Vdot_c0 == 0 and abs(VT - 1.0) < 1e-9, f"Vdot={Vdot_c0}, V(T)={VT:.12f}")

# k = 0: every point of q-axis is an equilibrium -> M = whole axis, not just origin
fk0 = f.subs(k, 0)
c.check("limit k=0: (q0,0) is an equilibrium for any q0, so M != {0} (k>0 essential)",
        sp.simplify(fk0.subs(x2, 0)) == sp.zeros(2, 1), f"f(q,0)|k=0 = {list(fk0.subs(x2, 0))}")

# ---------------------------------------------------------------- units
# [m]=kg, [k]=N/m=kg/s^2, [c]=N s/m=kg/s, q in m. V in J=kg m^2/s^2; Vdot in W=kg m^2/s^3
# exponents (kg, m, s)
uV1 = np.array([1, 0, 0]) + 2 * np.array([0, 1, -1])
uV2 = np.array([1, 0, -2]) + 2 * np.array([0, 1, 0])
uVd = np.array([1, 0, -1]) + 2 * np.array([0, 1, -1])
c.check("units: both V terms are joules and c*qd^2 is watts = J/s",
        np.array_equal(uV1, uV2) and np.array_equal(uVd, uV1 - np.array([0, 0, 1])),
        f"V={uV1}, V2={uV2}, Vdot={uVd}")

c.finish()
