"""Verify 1.3.easy: two identical subsystems with summed outputs are not observable (circuit: rank W_o = 1 < 2, null dir [1,-1])."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.3.easy")

# ---------------------------------------------------------------------------
# 1. Derive the circuit model independently from KCL (ideal op-amps, virtual
#    ground), with the output node v2 possibly loaded by RL to ground.
# ---------------------------------------------------------------------------
R1, R2, R3, C2, RL = sp.symbols("R1 R2 R3 C2 R_L", positive=True)
v1, vo1, vo2, dvo1, dvo2, v2 = sp.symbols("v1 vo1 vo2 dvo1 dvo2 v2")

# KCL at each inverting node (at 0 V): current in via R1 + current in via R2||C2 from output = 0
eq1 = sp.Eq((v1 - 0) / R1 + (vo1 - 0) / R2 + C2 * dvo1, 0)
eq2 = sp.Eq((v1 - 0) / R1 + (vo2 - 0) / R2 + C2 * dvo2, 0)
sol = sp.solve([eq1, eq2], [dvo1, dvo2], dict=True)[0]
x = sp.Matrix([vo1, vo2])
f = sp.Matrix([sol[dvo1], sol[dvo2]])
A_c = f.jacobian(x)
B_c = f.jacobian(sp.Matrix([v1]))

# Output node v2: (vo1-v2)/R3 + (vo2-v2)/R3 = v2/RL ; unloaded case = RL -> oo
v2_loaded = sp.solve(sp.Eq((vo1 - v2) / R3 + (vo2 - v2) / R3, v2 / RL), v2)[0]
v2_open = sp.limit(v2_loaded, RL, sp.oo)
C_c = sp.Matrix([[sp.diff(v2_open, vo1), sp.diff(v2_open, vo2)]])
C_load = sp.Matrix([[sp.diff(v2_loaded, vo1), sp.diff(v2_loaded, vo2)]])

A_claim = -(1 / (R2 * C2)) * sp.eye(2)
B_claim = -(1 / (R1 * C2)) * sp.Matrix([1, 1])
C_claim = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2)]])
c.check("KCL-derived A equals claimed -(1/(R2 C2)) I",
        sp.simplify(A_c - A_claim) == sp.zeros(2, 2), f"A={A_c}")
c.check("KCL-derived B equals claimed -(1/(R1 C2))[1;1]",
        sp.simplify(B_c - B_claim) == sp.zeros(2, 1), f"B={B_c}")
c.check("KCL-derived C (unloaded v2) equals claimed [1/2,1/2]",
        sp.simplify(C_c - C_claim) == sp.zeros(1, 2), f"C={C_c}")

# ---------------------------------------------------------------------------
# 2. Exact observability matrix of the circuit
# ---------------------------------------------------------------------------
Wo = sp.Matrix.vstack(C_c, C_c * A_c)
Wo_claim = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2)],
                      [-1 / (2 * R2 * C2), -1 / (2 * R2 * C2)]])
c.check("W_o matches claimed matrix exactly",
        sp.simplify(Wo - Wo_claim) == sp.zeros(2, 2), f"Wo={Wo}")
c.check("det W_o == 0 identically (sympy exact)", sp.simplify(Wo.det()) == 0, f"det={sp.simplify(Wo.det())}")
c.check("rank W_o == 1 exactly (symbolic)", Wo.rank(simplify=True) == 1, f"rank={Wo.rank(simplify=True)}")
ns = Wo.nullspace(simplify=True)
c.check("null space of W_o is span{[1,-1]}",
        len(ns) == 1 and sp.simplify(ns[0][0] + ns[0][1]) == 0 and ns[0][0] != 0, f"ns={ns}")

# PBH test (different method): eigenvalue lam=-1/(R2C2) with geometric multiplicity 2,
# rank [lam I - A; C] < 2 -> unobservable
lam = -1 / (R2 * C2)
pbh = sp.Matrix.vstack(lam * sp.eye(2) - A_c, C_c)
c.check("PBH: rank[lam I - A; C] = 1 < 2 at lam=-1/(R2C2)", pbh.rank(simplify=True) == 1,
        f"rank={pbh.rank(simplify=True)}")

# Higher-power observability rows (exact): rank of [C; CA; CA^2; CA^3] still 1
Wo4 = sp.Matrix.vstack(*[C_c * A_c**k for k in range(4)])
c.check("extended observability [C;CA;CA^2;CA^3] rank 1", Wo4.rank(simplify=True) == 1, "")

# Loaded output node (R_L to ground) -- still symmetric, still unobservable
Wo_L = sp.Matrix.vstack(C_load, C_load * A_c)
c.check("with load R_L on v2, W_o still singular (det=0)", sp.simplify(Wo_L.det()) == 0,
        f"C_load={sp.simplify(C_load)}")

# Limiting case: R2 -> oo (pure integrators, A = 0)
Wo_int = Wo.applyfunc(lambda e: sp.limit(e, R2, sp.oo))
c.check("limit R2->oo (pure integrators): rank W_o = 1", Wo_int.rank() == 1, f"Wo={Wo_int}")
# Limiting case: R2 -> 0 (very fast leak); scaled second row direction still [1,1]
Wo_scaled = sp.Matrix.vstack(C_c, (C_c * A_c) * R2 * C2)
c.check("R2->0 scaled W_o rank 1", Wo_scaled.applyfunc(lambda e: sp.limit(e, R2, 0)).rank() == 1, "")

# Control experiment: non-identical branches (R2a != R2b) must be observable; the test
# would otherwise be blind.
R2a, R2b = sp.symbols("R2a R2b", positive=True)
A_ne = sp.diag(-1 / (R2a * C2), -1 / (R2b * C2))
Wo_ne = sp.Matrix.vstack(C_c, C_c * A_ne)
det_ne = sp.factor(Wo_ne.det())
c.check("control: R2a != R2b gives det W_o != 0 (observable)",
        sp.simplify(det_ne.subs(R2b, R2a)) == 0 and sp.simplify(det_ne.subs({R2a: 1, R2b: 2, C2: 1})) != 0,
        f"det={det_ne}")

# ---------------------------------------------------------------------------
# 3. Simulation: initial state [v,-v] gives y == 0; [v,v] does not; two initial
#    states differing by k[1,-1] yield identical outputs under random input.
# ---------------------------------------------------------------------------
vals = {R1: 10e3, R2: 47e3, R3: 1e3, C2: 1e-6}
An = np.array(A_c.subs(vals), dtype=float)
Bn = np.array(B_c.subs(vals), dtype=float)
Cn = np.array(C_c.subs(vals), dtype=float)
rng = np.random.default_rng(0)
freqs = rng.uniform(1, 200, 5)
amps = rng.normal(size=5)
u = lambda t: float(np.sum(amps * np.sin(freqs * t)))  # noqa: E731


def sim(x0, inp):
    s = solve_ivp(lambda t, xx: An @ xx + Bn[:, 0] * inp(t), (0, 0.2), x0,
                  t_eval=np.linspace(0, 0.2, 401), rtol=1e-12, atol=1e-14)
    return (Cn @ s.y).ravel()


y_anti = sim([1.3, -1.3], lambda t: 0.0)
c.check("sim: x0=[v,-v], u=0 -> y identically 0", np.max(np.abs(y_anti)) < 1e-9, f"max|y|={np.max(np.abs(y_anti)):.2e}")
y_sym = sim([1.3, 1.3], lambda t: 0.0)
c.check("sim control: x0=[v,v] gives nonzero y", np.max(np.abs(y_sym)) > 0.5, f"max|y|={np.max(np.abs(y_sym)):.3f}")
ya = sim([0.4, 0.7], u)
yb = sim([0.4 + 2.0, 0.7 - 2.0], u)
c.check("sim: x0 and x0+k[1,-1] indistinguishable under random input",
        np.max(np.abs(ya - yb)) < 1e-8, f"max diff={np.max(np.abs(ya - yb)):.2e}")
yc = sim([0.4 + 2.0, 0.7 + 2.0], u)
c.check("sim control: x0 and x0+k[1,1] ARE distinguishable", np.max(np.abs(ya - yc)) > 0.5,
        f"max diff={np.max(np.abs(ya - yc)):.3f}")

# ---------------------------------------------------------------------------
# 4. General block-diagram claim: random identical (A,B,C) subsystems, n=1..5, p=1..2
# ---------------------------------------------------------------------------
ok_all, ok_eq, ok_null, ok_sum = True, True, True, True
details = []
for trial in range(60):
    n = int(rng.integers(1, 6))
    p = int(rng.integers(1, 3))
    A = rng.normal(size=(n, n))
    Cs = rng.normal(size=(p, n))
    Ab = np.block([[A, np.zeros((n, n))], [np.zeros((n, n)), A]])
    Cb = np.hstack([Cs, Cs])
    W = np.vstack([Cs @ np.linalg.matrix_power(A, k) for k in range(n)])
    Wb = np.vstack([Cb @ np.linalg.matrix_power(Ab, k) for k in range(2 * n)])
    rW, rWb = np.linalg.matrix_rank(W), np.linalg.matrix_rank(Wb)
    if not (rWb <= n < 2 * n):
        ok_all = False
    if rWb != rW:
        ok_eq = False
    vv = rng.normal(size=n)
    if np.linalg.norm(Wb @ np.concatenate([vv, -vv])) > 1e-8 * np.linalg.norm(Wb) * np.linalg.norm(vv):
        ok_null = False
    details.append((n, p, rW, rWb))
c.check("random identical subsystems: rank W_o_bar <= n < 2n (60 trials)", ok_all, f"sample={details[:4]}")
c.check("random: rank W_o_bar == rank W (only x1+x2 visible)", ok_eq, "")
c.check("random: [v;-v] in kernel of W_o_bar", ok_null, "")

# Exact sympy instance of the general case (n=3, generic integers)
As = sp.Matrix([[0, 1, 0], [0, 0, 1], [-2, -3, -4]])
Cs3 = sp.Matrix([[1, 2, 0]])
Abar = sp.diag(As, As)
Cbar = Cs3.row_join(Cs3)
Wbar = sp.Matrix.vstack(*[Cbar * Abar**k for k in range(6)])
Wsing = sp.Matrix.vstack(*[Cs3 * As**k for k in range(3)])
c.check("exact n=3 instance: rank W = 3 (subsystem observable) yet rank W_bar = 3 < 6",
        Wsing.rank() == 3 and Wbar.rank() == 3, f"rankW={Wsing.rank()} rankWbar={Wbar.rank()}")

c.finish()
