"""Verify 1.41.medium: observer for (x,u0) + u=-K xhat - u0hat gives poles pc*po, x->0, u->-u0, controller has pole at s=0."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.signal import place_poles

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.41.medium")
rng = np.random.default_rng(4141)


def closed_loop_matrix(A, B, C, K, Lx, l0):
    """Full closed loop built directly from the ORIGINAL observer equations.

    state z = (x, u0, xhat, u0hat); u = -K xhat - u0hat (not using the claimed F-form).
    """
    n = A.shape[0]
    N = 2 * n + 2
    ix, i0, ixh, i0h = slice(0, n), n, slice(n + 1, 2 * n + 1), 2 * n + 1
    # u as a row vector over z
    U = np.zeros(N)
    U[ixh] = -K.ravel()
    U[i0h] = -1.0
    Y = np.zeros(N)
    Y[ix] = C.ravel()
    Yh = np.zeros(N)
    Yh[ixh] = C.ravel()
    M = np.zeros((N, N))
    # x' = A x + B(u + u0)
    M[ix, ix] += A
    M[ix, :] += np.outer(B.ravel(), U)
    M[ix, i0] += B.ravel()
    # u0' = 0
    # xhat' = A xhat + B(u + u0hat) + Lx (y - C xhat)
    M[ixh, ixh] += A
    M[ixh, :] += np.outer(B.ravel(), U)
    M[ixh, i0h] += B.ravel()
    M[ixh, :] += np.outer(Lx.ravel(), Y - Yh)
    # u0hat' = l0 (y - C xhat)
    M[i0h, :] += l0 * (Y - Yh)
    return M, U


def controller_ss(A, B, C, K, Lx, l0):
    """Controller (input y, output u) from original observer eqs, numerically substituted."""
    n = A.shape[0]
    # state w = (xhat, u0hat); u = Ck w
    Ck = np.concatenate([-K.ravel(), [-1.0]])
    Ak = np.zeros((n + 1, n + 1))
    Ak[:n, :n] = A - np.outer(Lx.ravel(), C.ravel())
    Ak[:n, :] += np.outer(B.ravel(), Ck)
    Ak[:n, n] += B.ravel()
    Ak[n, :n] = -l0 * C.ravel()
    Bk = np.concatenate([Lx.ravel(), [l0]])
    return Ak, Bk, Ck


def rand_poles(m):
    """Distinct stable poles, some complex pairs."""
    out = []
    while len(out) < m:
        if m - len(out) >= 2 and rng.random() < 0.4:
            re = -rng.uniform(0.5, 3.0)
            im = rng.uniform(0.3, 3.0)
            out += [complex(re, im), complex(re, -im)]
        else:
            out.append(-rng.uniform(0.5, 3.0))
    return np.array(out)


def match_err(eigs, targets):
    eigs = list(eigs)
    worst = 0.0
    for t in targets:
        d = [abs(e - t) for e in eigs]
        j = int(np.argmin(d))
        worst = max(worst, d[j] / (1 + abs(t)))
        eigs.pop(j)
    return worst


n_ok = 0
worst_sep = 0.0
worst_cp = 0.0
worst_ack = 0.0
worst_sim = 0.0
worst_ctrl_tf = 0.0
zero_eig_ctrl = 0.0
min_residue = np.inf
worst_PS0 = 0.0
worst_T0 = 0.0
n_tf = 0
n_integrator = 0
for trial in range(400):
    if n_ok >= 200:
        break
    n = int(rng.integers(1, 5))
    A = rng.normal(size=(n, n))
    if trial % 4 == 0 and n >= 2:
        # edge case: plant with an integrator (eigenvalue 0 of A)
        A[:, 0] = 0.0
    if trial % 7 == 0:
        # edge case: lightly damped / marginal oscillatory modes
        A = A - A.T
    B = rng.normal(size=(n, 1))
    C = rng.normal(size=(1, n))
    Aa = np.block([[A, B], [np.zeros((1, n)), np.zeros((1, 1))]])
    Ca = np.concatenate([C.ravel(), [0.0]])[None, :]
    Wc = np.hstack([np.linalg.matrix_power(A, k) @ B for k in range(n)])
    Woa = np.vstack([Ca @ np.linalg.matrix_power(Aa, k) for k in range(n + 1)])
    if np.linalg.cond(Wc) > 1e6 or np.linalg.cond(Woa) > 1e6:
        continue
    pc = rand_poles(n)
    po = rand_poles(n + 1)
    # keep the two sets separated so matching is unambiguous
    if min(abs(a - b) for a in pc for b in po) < 0.05:
        continue
    try:
        K = place_poles(A, B, pc).gain_matrix
        La = place_poles(Aa.T, Ca.T, po).gain_matrix.T
    except Exception:
        continue
    Lx, l0 = La[:n, 0], float(La[n, 0])
    # numerical-conditioning filter (not a claim filter): skip near-unobservable / near-zero-at-0 plants
    # whose gains are huge, since eigenvalues of the resulting near-defective matrices are unreliable.
    rosen = np.block([[A, B], [C, np.zeros((1, 1))]])
    if max(np.linalg.norm(K), np.linalg.norm(La)) > 30 or np.linalg.svd(rosen, compute_uv=False)[-1] < 0.05:
        continue

    # Ackermann formula claim: La = po(Aa) Woa^{-1} e_{n+1}
    pcoef = np.real(np.poly(po))
    poA = sum(cf * np.linalg.matrix_power(Aa, n + 1 - i) for i, cf in enumerate(pcoef))
    e = np.zeros(n + 1)
    e[-1] = 1
    Lack = poA @ np.linalg.solve(Woa, e)
    worst_ack = max(worst_ack, match_err(np.linalg.eigvals(Aa - np.outer(Lack, Ca)), po))

    # separation: closed loop (built from raw equations) eigenvalues = pc U po U {0 (u0 state)}
    M, U = closed_loop_matrix(A, B, C, K, Lx, l0)
    worst_sep = max(worst_sep, match_err(np.linalg.eigvals(M), list(pc) + list(po) + [0.0]))
    # char poly comparison at random complex points (well conditioned, independent of eigen-solver)
    for s in rng.normal(size=4) + 1j * rng.normal(size=4):
        lhs = np.linalg.det(s * np.eye(2 * n + 2) - M)
        rhs = s * np.prod(s - pc) * np.prod(s - po)
        worst_cp = max(worst_cp, abs(lhs - rhs) / (abs(rhs) + 1e-12))

    # time response: x -> 0, u0hat -> u0, u -> -u0 for random constant u0 and initial conditions
    z0 = rng.normal(size=2 * n + 2) * 2
    u0 = z0[n]
    zT = expm(M * 40.0) @ z0
    xT = zT[:n]
    u0hT = zT[2 * n + 1]
    uT = U @ zT
    worst_sim = max(worst_sim, np.max(np.abs(xT)) / (1 + abs(u0)), abs(u0hT - u0) / (1 + abs(u0)),
                    abs(uT + u0) / (1 + abs(u0)))

    # controller: realization from raw equations vs claimed C_fb formula
    Ak, Bk, Ck = controller_ss(A, B, C, K, Lx, l0)
    zero_eig_ctrl = max(zero_eig_ctrl, np.min(np.abs(np.linalg.eigvals(Ak))))
    F = A - B @ K - np.outer(Lx, C.ravel())
    for s in 0.3 * rng.normal(size=3) + 1j * rng.uniform(0.2, 5, size=3):
        Cfb_real = -(Ck @ np.linalg.solve(s * np.eye(n + 1) - Ak, Bk))
        g = np.linalg.solve(s * np.eye(n) - F, Lx)
        Cfb_claim = K.ravel() @ g + l0 / s * (1 - C.ravel() @ g)
        worst_ctrl_tf = max(worst_ctrl_tf, abs(Cfb_real - Cfb_claim) / (1 + abs(Cfb_real)))
    # pole at 0 really present (not cancelled): w*|Cfb(jw)| -> nonzero residue as w -> 0
    if np.min(np.abs(np.linalg.eigvals(F))) > 1e-3:
        w = 1e-7
        Cfb_small = -(Ck @ np.linalg.solve(1j * w * np.eye(n + 1) - Ak, Bk))
        res = abs(w * Cfb_small)
        min_residue = min(min_residue, res / (1 + abs(l0)))
        # loop at s -> 0: PS(0) = 0, T(0) = 1 (using P from (A,B,C))
        if np.min(np.abs(np.linalg.eigvals(A))) > 1e-3:
            # Evaluate DC directly on the stable closed-loop realization.
            # A finite jw sample is not a DC limit and can have O(w) bias.
            dynamic = [i for i in range(2 * n + 2) if i != n]
            steady = np.zeros(2 * n + 2)
            steady[n] = 1.0
            steady[dynamic] = np.linalg.solve(-M[np.ix_(dynamic, dynamic)], M[dynamic, n])
            worst_PS0 = max(worst_PS0, abs(C.ravel() @ steady[:n]))
            worst_T0 = max(worst_T0, abs(U @ steady + 1.0))
            n_tf += 1
        else:
            n_integrator += 1
    n_ok += 1

c.check("enough random instances tested", n_ok >= 150, f"{n_ok} instances (n=1..4, incl. integrators and skew A)")
c.check("Ackermann La = po(Aa) Woa^-1 e places eig(Aa-LaCa) at roots of po", worst_ack < 1e-5,
        f"worst rel root mismatch {worst_ack:.2e}")
c.check("closed loop (raw observer eqs) eigenvalues = roots(pc) U roots(po) U {0 for u0 state}",
        worst_sep < 1e-4, f"worst rel mismatch {worst_sep:.2e}")
c.check("closed loop det(sI-M) = s*pc(s)*po(s) at random complex s", worst_cp < 1e-8,
        f"worst rel diff {worst_cp:.2e}")
c.check("simulation: x->0, u0hat->u0, u->-u0 for random constant u0 and ICs (t=40)",
        worst_sim < 1e-6, f"worst normalized residual {worst_sim:.2e}")
c.check("claimed C_fb(s) formula = transfer function of controller realization from raw eqs",
        worst_ctrl_tf < 1e-8, f"worst rel diff {worst_ctrl_tf:.2e}")
c.check("controller matrix has eigenvalue 0", zero_eig_ctrl < 1e-8, f"max min|eig(Ak)| = {zero_eig_ctrl:.2e}")
c.check("controller pole at 0 not cancelled (|w*Cfb(jw)| nonzero as w->0)", min_residue > 1e-6,
        f"min normalized residue {min_residue:.2e}")
c.check("loop at s->0: PS(0)=0 and T(0)=1", n_tf > 20 and worst_PS0 < 1e-5 and worst_T0 < 1e-5,
        f"{n_tf} instances, max|PS(0)|={worst_PS0:.2e}, max|T(0)-1|={worst_T0:.2e}; integrator plants {n_integrator}")

# ---- exact symbolic check, first-order plant with general symbols ----
s, a, b, cc, k, lx, l0s = sp.symbols("s a b c k l_x l_0")
A1 = sp.Matrix([[-a]])
B1 = sp.Matrix([[b]])
C1 = sp.Matrix([[cc]])
# closed loop on (x, u0, xhat, u0hat) from raw equations
M1 = sp.Matrix([
    [-a, b, -b * k, -b],
    [0, 0, 0, 0],
    [lx * cc, 0, -a - b * k - lx * cc, -b + b],
    [l0s * cc, 0, -l0s * cc, 0],
])
cp = sp.expand((s * sp.eye(4) - M1).det())
Aa1 = sp.Matrix([[-a, b], [0, 0]])
LaCa = sp.Matrix([[lx], [l0s]]) * sp.Matrix([[cc, 0]])
po1 = (s * sp.eye(2) - Aa1 + LaCa).det()
target = sp.expand(s * (s + a + b * k) * po1)
c.check("exact (sympy, 1st-order symbolic plant): det(sI-M) = s * pc(s) * po(s)",
        sp.simplify(cp - target) == 0, f"po(s) = {sp.expand(po1)}")
# controller TF symbolic: pole at 0 with residue l0*(1 - c*lx/(a+bk+lx c)) evaluated
Akk = sp.Matrix([[-a - b * k - lx * cc, 0], [-l0s * cc, 0]])
Bkk = sp.Matrix([lx, l0s])
Ckk = sp.Matrix([[-k, -1]])
Cfb = sp.simplify(-(Ckk * (s * sp.eye(2) - Akk).inv() * Bkk)[0, 0])
num, den = sp.fraction(sp.together(Cfb))
res0 = sp.simplify(sp.limit(s * Cfb, s, 0))
c.check("exact: controller C_fb has pole at s=0 with residue l0*(a+bk)/(a+bk+lx c) (nonzero generically)",
        sp.simplify(res0 - l0s * (a + b * k) / (a + b * k + lx * cc)) == 0 and sp.simplify(den.subs(s, 0)) == 0,
        f"Cfb = {sp.factor(Cfb)}")

# ---- limiting case: u0 = 0 (no offset) still converges; observer start correct -> e stays 0 ----
A = np.array([[0.0, 1.0], [0.0, 0.0]])  # double integrator (A has eigenvalue 0)
B = np.array([[0.0], [1.0]])
C = np.array([[1.0, 0.0]])
Aa = np.block([[A, B], [np.zeros((1, 3))]])
Ca = np.array([[1.0, 0, 0]])
K = place_poles(A, B, [-1.0, -2.0]).gain_matrix
La = place_poles(Aa.T, Ca.T, [-3.0, -4.0, -5.0]).gain_matrix.T
M, U = closed_loop_matrix(A, B, C, K, La[:2, 0], float(La[2, 0]))
z0 = np.array([1.0, -0.5, 0.7, 1.0, -0.5, 0.7])  # xhat=x, u0hat=u0 exactly
zt = expm(M * 0.7) @ z0
c.check("limit: perfect initial estimate => error stays exactly 0 (input cancels in error dynamics)",
        np.max(np.abs(zt[3:] - zt[:3])) < 1e-12, f"max |e(0.7)| = {np.max(np.abs(zt[3:] - zt[:3])):.1e}")
z0 = np.array([1.0, -0.5, 0.0, 0.0, 0.0, 0.0])
zT = expm(M * 30) @ z0
c.check("limit: u0 = 0 and integrator plant: x->0 and u0hat->0", np.max(np.abs(zT)) < 1e-8,
        f"max|z(30)| = {np.max(np.abs(zT)):.1e}")

# ---- edge case: plant zero at s=0 -> augmented pair NOT detectable, rank [[A,B],[C,0]] = n ----
Az = sp.Matrix([[0, 1], [-2, -3]])
Bz = sp.Matrix([0, 1])
Cz = sp.Matrix([[0, 1]])  # P(s) = s/(s^2+3s+2)
Aaz = sp.Matrix.vstack(sp.Matrix.hstack(Az, Bz), sp.zeros(1, 3))
Caz = sp.Matrix.hstack(Cz, sp.zeros(1, 1))
pbh0 = sp.Matrix.vstack(-Aaz, Caz).rank()  # PBH at lambda = 0
rosen = sp.Matrix.vstack(sp.Matrix.hstack(Az, Bz), sp.Matrix.hstack(Cz, sp.zeros(1, 1))).rank()
Pz = sp.simplify((Cz * (s * sp.eye(2) - Az).inv() * Bz)[0, 0])
c.check("edge: plant zero at s=0 => PBH rank at 0 = n (undetectable) and rank[[A,B],[C,0]] = n",
        pbh0 == 2 and rosen == 2 and Pz.subs(s, 0) == 0, f"PBH rank {pbh0}, Rosenbrock rank {rosen}, P={Pz}")
# and the generic random case: PBH at 0 equals Rosenbrock rank (identity claimed in text)
mism = 0
for _ in range(50):
    n = int(rng.integers(1, 5))
    A = sp.Matrix(rng.integers(-3, 4, size=(n, n)).tolist())
    B = sp.Matrix(rng.integers(-3, 4, size=(n, 1)).tolist())
    C = sp.Matrix(rng.integers(-3, 4, size=(1, n)).tolist())
    Aa = sp.Matrix.vstack(sp.Matrix.hstack(A, B), sp.zeros(1, n + 1))
    Ca = sp.Matrix.hstack(C, sp.zeros(1, 1))
    r1 = sp.Matrix.vstack(-Aa, Ca).rank()
    r2 = sp.Matrix.vstack(sp.Matrix.hstack(A, B), sp.Matrix.hstack(C, sp.zeros(1, 1))).rank()
    mism += int(r1 != r2)
c.check("exact: PBH rank of (Aa,Ca) at 0 equals rank[[A,B],[C,0]] on 50 random integer plants", mism == 0,
        f"{mism} mismatches")

# ---- units: u0hat has units of u: l0 * C * x must be [u]/[s]; check scaling invariance ----
# scaling y by gamma (C -> gamma C) and the observer gain l0 -> l0/gamma, Lx -> Lx/gamma leaves u unchanged
A = np.array([[-1.0, 2.0], [0.0, -3.0]])
B = np.array([[1.0], [1.0]])
C = np.array([[1.0, 1.0]])
K = place_poles(A, B, [-1.5, -2.5]).gain_matrix
Aa = np.block([[A, B], [np.zeros((1, 3))]])
La = place_poles(Aa.T, np.array([[1.0, 1, 0]]).T, [-2.0, -3.0, -4.0]).gain_matrix.T
z0 = np.array([0.3, -0.2, 1.3, 0, 0, 0])
M1n, U1 = closed_loop_matrix(A, B, C, K, La[:2, 0], float(La[2, 0]))
M2n, U2 = closed_loop_matrix(A, B, 1000 * C, K, La[:2, 0] / 1000, float(La[2, 0]) / 1000)
u1 = U1 @ expm(M1n * 1.3) @ z0
u2 = U2 @ expm(M2n * 1.3) @ z0
c.check("units: rescaling y (mV vs V) with gains rescaled leaves u(t) unchanged", abs(u1 - u2) < 1e-9,
        f"u1={u1:.6f}, u2={u2:.6f}")

# Independent adaptive integrators against the matrix exponential; retain a
# stable unreachable/unobservable plant mode allowed by the actual assumptions.
from scipy.integrate import solve_ivp  # noqa: E402

A = np.diag([-1.0, -2.0])
B = np.array([[1.0], [0.0]])
C = np.array([[1.0, 0.0]])
K = np.array([[2.0, 0.0]])
Lx = np.array([6.0, 0.0])
l0 = 12.0  # observable augmented block has poles -3, -4
M, U = closed_loop_matrix(A, B, C, K, Lx, l0)
z0 = np.array([1.0, -0.5, 1.7, -0.3, 0.8, -0.2])
times = np.linspace(0, 20, 201)
exact = np.column_stack([expm(M * t) @ z0 for t in times])
trajectories = []
for method in ('RK45', 'Radau'):
    sol = solve_ivp(lambda t, z: M @ z, (0, 20), z0, method=method,
                    t_eval=times, rtol=1e-10, atol=1e-12)
    c.check(f'{method}: nonminimal stabilizable/detectable plant agrees with expm',
            sol.success and np.max(np.abs(sol.y - exact)) < 1e-8,
            f'max error={np.max(np.abs(sol.y - exact)):.2e}')
    trajectories.append(sol.y)
c.check('RK45 and Radau agree at tight tolerances',
        np.max(np.abs(trajectories[0] - trajectories[1])) < 1e-8, '')
c.check('stable hidden plant mode decays; offset estimate converges',
        np.max(np.abs(exact[[0, 1, 3, 4], -1])) < 1e-8
        and abs(exact[5, -1] - z0[2]) < 1e-8, '')

# Polynomial identity proves noncancellation even if F is singular.
Fsym = sp.Matrix([[0, 1], [-2, -3]])
Lsym = sp.Matrix([2, 3])
Csym = sp.Matrix([[1, 0]])
R = s * sp.eye(2) - Fsym
c.check('exact determinant identity for integral-mode numerator',
        sp.expand(R.det() - (Csym * R.adjugate() * Lsym)[0]
                  - (R - Lsym * Csym).det()) == 0, '')
c.finish()
