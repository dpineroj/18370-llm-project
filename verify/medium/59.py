"""Verify 1.59.medium: calP = [[0,P,P],[0,1,1],[1,P,P]], calC = -C, H_zw = [[-T, PS],[-CS, S]]."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import signal
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.59.medium")
rng = np.random.default_rng(59)

# ---------------- claimed objects ----------------
Ps, Cs = sp.symbols("P C")
calP_claim = sp.Matrix([[0, Ps, Ps], [0, 1, 1], [1, Ps, Ps]])
calC_claim = -Cs
den = 1 + Ps * Cs
H_claim = sp.Matrix([[-Ps * Cs / den, Ps / den], [-Cs / den, 1 / den]])

# ---------------- 1. symbolic: solve Figure 11.1 block equations directly ----------------
e, u, nu, eta, y, n, d, r, F = sp.symbols("e u nu eta y n d r F")
fig111 = [
    sp.Eq(e, F * r - y),
    sp.Eq(u, Cs * e),
    sp.Eq(nu, u + d),
    sp.Eq(eta, Ps * nu),
    sp.Eq(y, eta + n),
]
sol = sp.solve([q.subs(r, 0) for q in fig111], [e, u, nu, eta, y], dict=True)[0]
H_direct = sp.Matrix(
    [
        [sp.diff(sol[eta], n), sp.diff(sol[eta], d)],
        [sp.diff(sol[nu], n), sp.diff(sol[nu], d)],
    ]
)
diffH = sp.simplify(H_direct - H_claim)
c.check(
    "H_zw from direct solve of Fig 11.1 equals claimed H_zw (symbolic)",
    diffH == sp.zeros(2, 2),
    f"H_direct={sp.simplify(H_direct)}",
)

# ---------------- 2. open-loop generalized plant: cut the loop at u ----------------
sol_open = sp.solve(
    [sp.Eq(nu, u + d), sp.Eq(eta, Ps * nu), sp.Eq(y, eta + n)], [nu, eta, y], dict=True
)[0]
outs = [sol_open[eta], sol_open[nu], sol_open[y]]
ins = [n, d, u]
calP_direct = sp.Matrix(3, 3, lambda i, j: sp.diff(outs[i], ins[j]))
c.check(
    "calP from open-loop Fig 11.1 (loop cut at u) equals claimed calP",
    sp.simplify(calP_direct - calP_claim) == sp.zeros(3, 3),
    f"calP_direct={calP_direct.tolist()}",
)

# controller relation u = calC y: from e = -y (r=0), u = C e
u_of_y = sp.solve([sp.Eq(e, -y), sp.Eq(u, Cs * e)], [e, u], dict=True)[0][u]
c.check(
    "controller in u = calC*y convention is calC = -C",
    sp.simplify(u_of_y / y - calC_claim) == 0,
    f"u/y = {sp.simplify(u_of_y / y)}",
)

# ---------------- 3. LFT of claimed calP, calC reproduces claimed H ----------------
P11 = calP_claim[0:2, 0:2]
P12 = calP_claim[0:2, 2]
P21 = calP_claim[2, 0:2]
P22 = calP_claim[2, 2]
H_lft = P11 + P12 * calC_claim * (1 - P22 * calC_claim) ** -1 * P21
c.check(
    "lower LFT of claimed (calP, calC) equals claimed H_zw",
    sp.simplify(H_lft - H_claim) == sp.zeros(2, 2),
    f"H_lft={sp.simplify(H_lft).tolist()}",
)

# sign sensitivity: calC = +C must NOT give the same H (so the check above can fail)
H_wrong = P11 + P12 * Cs * (1 - P22 * Cs) ** -1 * P21
c.check(
    "sign sensitivity: calC=+C gives a different H (checks are discriminating)",
    sp.simplify(H_wrong - H_claim) != sp.zeros(2, 2),
    "",
)

# ---------------- 4. numeric: random complex P, C values, solve full 5x5 linear system ----------------
maxerr = 0.0
for _ in range(500):
    Pv = complex(rng.normal(), rng.normal()) * 10 ** rng.uniform(-3, 3)
    Cv = complex(rng.normal(), rng.normal()) * 10 ** rng.uniform(-3, 3)
    if abs(1 + Pv * Cv) < 1e-6:
        continue
    # unknowns [e,u,nu,eta,y]; equations: e+y=0, u-Ce=0, nu-u=d, eta-P nu=0, y-eta=n
    A = np.array(
        [
            [1, 0, 0, 0, 1],
            [-Cv, 1, 0, 0, 0],
            [0, -1, 1, 0, 0],
            [0, 0, -Pv, 1, 0],
            [0, 0, 0, -1, 1],
        ],
        dtype=complex,
    )
    Hn = np.zeros((2, 2), complex)
    for j, (nv, dv) in enumerate([(1, 0), (0, 1)]):
        x = np.linalg.solve(A, np.array([0, 0, dv, 0, nv], complex))
        Hn[0, j] = x[3]
        Hn[1, j] = x[2]
    S = 1 / (1 + Pv * Cv)
    Hc = np.array([[-Pv * Cv * S, Pv * S], [-Cv * S, S]])
    maxerr = max(maxerr, np.max(np.abs(Hn - Hc)) / (1 + np.max(np.abs(Hc))))
c.check("500 random complex (P,C): numeric loop solve matches claim", maxerr < 1e-9, f"max rel err={maxerr:.2e}")

# ---------------- 5. frequency-grid check with concrete dynamics ----------------
# P = 1/(s+1)^2 ; C = 2 + 1/s (PI)
w = np.logspace(-3, 3, 100000)
s = 1j * w
Pw = 1 / (s + 1) ** 2
Cw = 2 + 1 / s
# vectorised solve of the 5x5 system for every frequency
N = len(w)
A = np.zeros((N, 5, 5), complex)
A[:, 0, 0] = 1; A[:, 0, 4] = 1
A[:, 1, 0] = -Cw; A[:, 1, 1] = 1
A[:, 2, 1] = -1; A[:, 2, 2] = 1
A[:, 3, 2] = -Pw; A[:, 3, 3] = 1
A[:, 4, 3] = -1; A[:, 4, 4] = 1
bn = np.zeros((N, 5, 1), complex); bn[:, 4, 0] = 1
bd = np.zeros((N, 5, 1), complex); bd[:, 2, 0] = 1
xn = np.linalg.solve(A, bn)[:, :, 0]
xd = np.linalg.solve(A, bd)[:, :, 0]
Sw = 1 / (1 + Pw * Cw)
errs = [
    np.max(np.abs(xn[:, 3] - (-Pw * Cw * Sw))),
    np.max(np.abs(xd[:, 3] - Pw * Sw)),
    np.max(np.abs(xn[:, 2] - (-Cw * Sw))),
    np.max(np.abs(xd[:, 2] - Sw)),
]
c.check("1e5-point frequency grid (P=1/(s+1)^2, C=PI) matches all 4 entries", max(errs) < 1e-9, f"errs={errs}")

# ---------------- 6. time simulation of Fig 11.1 vs GoF step responses ----------------
# P = 1/(s+1)^2: x1' = x2, x2' = -x1 - 2 x2 + nu, eta = x1 ; C = 2 + 1/s: xc' = e, u = xc + 2 e
def sim(nstep, dstep, T=20.0):
    def f(t, x):
        x1, x2, xc = x
        yv = x1 + nstep
        ev = -yv
        uv = xc + 2 * ev
        nuv = uv + dstep
        return [x2, -x1 - 2 * x2 + nuv, ev]

    tt = np.linspace(0, T, 4001)
    so = solve_ivp(f, (0, T), [0, 0, 0], t_eval=tt, rtol=1e-10, atol=1e-12)
    x1, x2, xc = so.y
    yv = x1 + nstep
    ev = -yv
    uv = xc + 2 * ev
    return tt, x1, uv + dstep


# GoF as polynomial TFs: P = 1/(s^2+2s+1), C = (2s+1)/s; 1+PC denom = s(s+1)^2 + (2s+1)
Dp = np.array([1, 2, 1.0]); Np = np.array([1.0])
Dc = np.array([1, 0.0]); Nc = np.array([2, 1.0])
Dcl = np.polyadd(np.polymul(Dp, Dc), np.polymul(Np, Nc))
gof = {
    "T": (np.polymul(Np, Nc), Dcl),
    "PS": (np.polymul(Np, Dc), Dcl),
    "CS": (np.polymul(Nc, Dp), Dcl),
    "S": (np.polymul(Dp, Dc), Dcl),
}
tt, eta_n, nu_n = sim(1.0, 0.0)
_, eta_d, nu_d = sim(0.0, 1.0)


def step(key):
    num, dn = gof[key]
    _, yy = signal.step((num, dn), T=tt)
    return yy


sim_errs = {
    "eta<-n = -T": np.max(np.abs(eta_n - (-step("T")))),
    "eta<-d = PS": np.max(np.abs(eta_d - step("PS"))),
    "nu<-n = -CS (excluding t=0 impulse-free feedthrough)": np.max(np.abs(nu_n[1:] - (-step("CS"))[1:])),
    "nu<-d = S": np.max(np.abs(nu_d - step("S"))),
}
c.check("time simulation of Fig 11.1 matches step responses of claimed entries", max(sim_errs.values()) < 1e-6, str({k: f"{v:.1e}" for k, v in sim_errs.items()}))

# ---------------- 7. limiting cases ----------------
c.check(
    "limit C=0 (open loop): H -> [[0, P],[0, 1]]",
    sp.simplify(H_claim.subs(Cs, 0) - sp.Matrix([[0, Ps], [0, 1]])) == sp.zeros(2, 2),
    "",
)
Hinf = H_claim.applyfunc(lambda x: sp.limit(x, Cs, sp.oo))
c.check(
    "limit C->inf (high gain): H -> [[-1, 0],[-1/P, 0]]",
    sp.simplify(Hinf - sp.Matrix([[-1, 0], [-1 / Ps, 0]])) == sp.zeros(2, 2),
    f"{Hinf.tolist()}",
)
c.check(
    "limit P=0: H -> [[0,0],[-C, 1]]",
    sp.simplify(H_claim.subs(Ps, 0) - sp.Matrix([[0, 0], [-Cs, 1]])) == sp.zeros(2, 2),
    "",
)

# ---------------- 8. dimension sanity ----------------
# eta,n,y share units Y; nu,u,d share units U; P: U->Y, C: Y->U.
# Assign unit exponents: P ~ Y/U, C ~ U/Y. Entry (i,j) must have units [z_i]/[w_j].
Yu, Uu = sp.symbols("Y U", positive=True)
sub = {Ps: Yu / Uu, Cs: Uu / Yu}
expected = sp.Matrix([[Yu / Yu, Yu / Uu], [Uu / Yu, Uu / Uu]])
# each claimed entry is (monomial) / (1 + PC); PC dimensionless, so check numerators
nums = (H_claim * den).applyfunc(sp.simplify).subs(sub)
c.check(
    "dimensions: PC dimensionless and each entry has units [z_i]/[w_j]",
    sp.simplify((Ps * Cs).subs(sub)) == 1
    and all(sp.simplify(sp.Abs(nums[i, j]) / expected[i, j]) == 1 for i in range(2) for j in range(2)),
    f"nums={nums.tolist()}",
)

c.finish()
