"""Verify 1.20.medium: Keynesian model, A=[[a,a],[ab-b,ab]], B=[a,ab], Cout=[1,1], D=1; I_e=0, Y_e=G_e/(1-a); x4 multiplier at a=0.75."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.20.medium")
a, b = sp.symbols("a b", real=True)

# Claimed model
A_cl = sp.Matrix([[a, a], [a * b - b, a * b]])
B_cl = sp.Matrix([a, a * b])
C_cl = sp.Matrix([[1, 1]])
D_cl = sp.Integer(1)


def raw_step(Ck, Ik, Gk, av, bv):
    """One step of the ORIGINAL difference equations (no state model)."""
    Yk = Ck + Ik + Gk
    Cn = av * Yk
    In = bv * (Cn - Ck)
    return Cn, In, Yk


# ---- symbolic: derive A,B,C,D by Jacobian of the raw update (independent of the claim's algebra) ----
Cs, Is, Gs = sp.symbols("C I G")
Cn, In, Yk = raw_step(Cs, Is, Gs, a, b)
F = sp.Matrix([Cn, In])
A_der = F.jacobian([Cs, Is])
B_der = F.jacobian([Gs])
C_der = sp.Matrix([Yk]).jacobian([Cs, Is])
D_der = sp.Matrix([Yk]).jacobian([Gs])
c.check("A from Jacobian of raw equations == claimed A", sp.simplify(A_der - A_cl) == sp.zeros(2, 2), f"A_der={A_der}")
c.check("B from Jacobian == claimed B", sp.simplify(B_der - B_cl) == sp.zeros(2, 1), f"B_der={B_der.T}")
c.check("C_out, D from Jacobian == claimed [1 1], 1", C_der == C_cl and D_der[0] == D_cl, f"C={C_der}, D={D_der}")
c.check("raw update is linear (no affine remainder)",
        sp.simplify(F - A_der * sp.Matrix([Cs, Is]) - B_der * Gs) == sp.zeros(2, 1), "")

# ---- numerical: random (a,b,G sequence, x0) - simulate raw equations vs claimed state model ----
rng = np.random.default_rng(20)
Af = sp.lambdify((a, b), A_cl, "numpy")
Bf = sp.lambdify((a, b), B_cl, "numpy")
maxerr = 0.0
for _ in range(300):
    av = rng.uniform(0.01, 0.99)
    bv = rng.choice([rng.uniform(0, 5), 0.0, rng.uniform(-3, 0)])
    Gseq = rng.normal(size=30) * 5
    C0, I0 = rng.normal(size=2) * 10
    x = np.array([C0, I0])
    Am, Bm = np.array(Af(av, bv), float), np.array(Bf(av, bv), float).ravel()
    Cr, Ir = C0, I0
    for k in range(30):
        Cr, Ir, Yr = raw_step(Cr, Ir, Gseq[k], av, bv)
        Ym = x.sum() + Gseq[k]
        x = Am @ x + Bm * Gseq[k]
        sc = 1 + abs(Cr) + abs(Ir)
        maxerr = max(maxerr, abs(Ym - Yr) / sc, abs(x[0] - Cr) / sc, abs(x[1] - Ir) / sc)
c.check("300 random instances: claimed state model reproduces raw recurrence (30 steps)", maxerr < 1e-9, f"max rel err={maxerr:.2e}")

# ---- equilibrium: solve raw equations symbolically for (Y,C,I) ----
Ye, Ce, Ie, Ge = sp.symbols("Y_e C_e I_e G_e")
sol = sp.solve([Ye - (Ce + Ie + Ge), Ce - a * Ye, Ie - b * (Ce - Ce)], [Ye, Ce, Ie], dict=True)
c.check("equilibrium of raw equations unique (a!=1)", len(sol) == 1, f"sol={sol}")
s0 = sol[0]
c.check("I_e = 0 at equilibrium", sp.simplify(s0[Ie]) == 0, f"I_e={s0[Ie]}")
c.check("Y_e = G_e/(1-a)", sp.simplify(s0[Ye] - Ge / (1 - a)) == 0, f"Y_e={sp.simplify(s0[Ye])}")
c.check("C_e = a G_e/(1-a)", sp.simplify(s0[Ce] - a * Ge / (1 - a)) == 0, f"C_e={sp.simplify(s0[Ce])}")
# the general relation Y_e = (I_e+G_e)/(1-a): solve with I_e free from the first two equations only
YeI = sp.solve([Ye - (Ce + Ie + Ge), Ce - a * Ye], [Ye, Ce], dict=True)[0][Ye]
c.check("Y_e = (I_e+G_e)/(1-a) from Y and C equations", sp.simplify(YeI - (Ie + Ge) / (1 - a)) == 0, f"{sp.simplify(YeI)}")
# via claimed state model: fixed point of x = A x + B G_e
xe = (sp.eye(2) - A_cl).LUsolve(B_cl * Ge)
c.check("state-model fixed point = [aG/(1-a), 0]", sp.simplify(xe - sp.Matrix([a * Ge / (1 - a), 0])) == sp.zeros(2, 1),
        f"xe={sp.simplify(xe).T}")
detIA = sp.factor((sp.eye(2) - A_cl).det())
c.check("det(I-A) = 1-a (independent of b)", sp.simplify(detIA - (1 - a)) == 0, f"det={detIA}")
Yxe = sp.simplify((C_cl * xe)[0] + D_cl * Ge)
c.check("Y from state model at equilibrium = G_e/(1-a)", sp.simplify(Yxe - Ge / (1 - a)) == 0, f"{Yxe}")
# DC gain of the transfer G->Y equals 1/(1-a)
z = sp.symbols("z")
H = sp.simplify((C_cl * (z * sp.eye(2) - A_cl).inv() * B_cl)[0] + D_cl)
c.check("DC gain H(z=1) = 1/(1-a)", sp.simplify(H.subs(z, 1) - 1 / (1 - a)) == 0, f"H(1)={sp.simplify(H.subs(z, 1))}")

# ---- multiplier at a = 0.75 ----
mult = sp.simplify((s0[Ye] / Ge).subs(a, sp.Rational(3, 4)))
c.check("exact multiplier dY_e/dG_e at a=3/4 equals 4", mult == 4, f"mult={mult}")
# simulate raw recurrence: permanent increase of G at a=0.75 with b in stable region
for bv in (0.0, 0.5, 1.0, 1.2):
    av = 0.75
    eig = np.linalg.eigvals(np.array(Af(av, bv), float))
    stable = np.max(np.abs(eig)) < 1
    G0, dG = 100.0, 10.0
    Cr, Ir = av * G0 / (1 - av), 0.0  # start at old equilibrium
    Ys = []
    for k in range(3000):
        Gk = G0 + dG
        Cr, Ir, Yr = raw_step(Cr, Ir, Gk, av, bv)
        Ys.append(Yr)
    Y_old = G0 / (1 - av)
    dY = Ys[-1] - Y_old
    c.check(f"sim raw eqns a=0.75,b={bv}: dY_e = 4 dG_e (stable={stable})", stable and abs(dY / dG - 4) < 1e-8,
            f"dY/dG={dY/dG:.10f}, |eig|max={np.max(np.abs(eig)):.3f}")

# ---- limiting / special cases ----
# b=0: I stays at I0*0 after one step; Y_e = G/(1-a) still
c.check("limit b=0: A=[[a,a],[0,0]], B=[a,0]",
        A_cl.subs(b, 0) == sp.Matrix([[a, a], [0, 0]]) and B_cl.subs(b, 0) == sp.Matrix([a, 0]), "")
# a->0: no consumption; Y_e = G_e
c.check("limit a->0: multiplier -> 1", sp.limit(s0[Ye] / Ge, a, 0) == 1, "")
# a->1: multiplier blows up
c.check("limit a->1-: multiplier -> +oo", sp.limit(s0[Ye] / Ge, a, 1, dir="-") == sp.oo, "")
# characteristic polynomial check: trace a(1+b), det ab
cp = sp.expand((z * sp.eye(2) - A_cl).det())
c.check("char poly z^2 - a(1+b) z + ab (Samuelson form)", sp.expand(cp - (z ** 2 - a * (1 + b) * z + a * b)) == 0, f"{cp}")
# multiplier independent of b: sweep b randomly, check (I-A)^{-1}B+D numerically
mm = []
for _ in range(200):
    bv = rng.uniform(-5, 5)
    Am, Bm = np.array(Af(0.75, bv), float), np.array(Bf(0.75, bv), float).ravel()
    mm.append(np.ones(2) @ np.linalg.solve(np.eye(2) - Am, Bm) + 1)
c.check("multiplier at a=0.75 equals 4 for 200 random b", np.max(np.abs(np.array(mm) - 4)) < 1e-9, f"max dev={np.max(np.abs(np.array(mm)-4)):.1e}")
# units: Y, C, I, G all in currency/period; A dimensionless entries; scaling G by 1000 scales Y_e by 1000
c.check("units: Y_e homogeneous degree 1 in G_e (currency in -> currency out)",
        sp.simplify(s0[Ye].subs(Ge, 1000 * Ge) - 1000 * s0[Ye]) == 0, "")

c.finish()
