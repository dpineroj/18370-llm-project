"""Verify 1.35.medium: two identical subsystems with a common input are not reachable; W_r = [W; W], rank W_r <= n < 2n."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.35.medium")
rng = np.random.default_rng(1350)


def ctrb(A, B):
    """Reachability matrix [B, AB, ..., A^{N-1}B] built by repeated multiplication (sympy exact)."""
    N = A.shape[0]
    cols = [B]
    for _ in range(N - 1):
        cols.append(A * cols[-1])
    return sp.Matrix.hstack(*cols)


def combined(A, B):
    n = A.shape[0]
    Abar = sp.diag(A, A)
    Bbar = sp.Matrix.vstack(B, B)
    assert Abar.shape == (2 * n, 2 * n)
    return Abar, Bbar


# ---------------------------------------------------------------- 1. exact rank tests on random integer instances
n_inst = 0
rank_ok = True
stack_ok = True
null_ok = True
equal_single_ok = True
worst = ""
for trial in range(70):
    n = int(rng.integers(1, 5))
    m = int(rng.integers(1, 3))
    A = sp.Matrix(rng.integers(-3, 4, size=(n, n)).tolist())
    B = sp.Matrix(rng.integers(-2, 3, size=(n, m)).tolist())
    if trial % 4 == 0:  # bias toward degenerate cases: B = 0 or A = 0
        A = sp.zeros(n, n) if trial % 8 == 0 else A
    if trial % 10 == 3:
        B = sp.zeros(n, m)
    Abar, Bbar = combined(A, B)
    Wr = ctrb(Abar, Bbar)  # 2n x 2nm
    r = Wr.rank()
    W1 = ctrb(A, B)  # n x nm, single subsystem
    r1 = W1.rank()
    # W with 2n blocks
    Wlong = sp.Matrix.hstack(*[A**k * B for k in range(2 * n)])
    n_inst += 1
    if not (r <= n and r < 2 * n):
        rank_ok = False
        worst = f"n={n}, m={m}, rank={r}"
    if Wr != sp.Matrix.vstack(Wlong, Wlong):
        stack_ok = False
    # left null vectors (v, -v)
    for _ in range(2):
        v = sp.Matrix(rng.integers(-5, 6, size=(n, 1)).tolist())
        lv = sp.Matrix.vstack(v, -v).T
        if (lv * Wr) != sp.zeros(1, Wr.shape[1]):
            null_ok = False
    # left null space dimension >= n
    if 2 * n - r < n:
        null_ok = False
    # rank W_r == rank of single-system reachability matrix (Cayley-Hamilton claim)
    if r != r1:
        equal_single_ok = False

c.check("rank W_r <= n < 2n for every random instance (exact sympy rank)", rank_ok, f"{n_inst} instances {worst}")
c.check("W_r computed from (Abar,Bbar) equals [W; W] with W=[B..A^(2n-1)B]", stack_ok, f"{n_inst} instances")
c.check("(v,-v) is a left null vector of W_r; left null space dim >= n", null_ok, f"{n_inst} instances")
c.check("rank W_r == rank of single subsystem's reachability matrix", equal_single_ok, f"{n_inst} instances")

# rank W_r == n iff subsystem reachable, with targeted reachable and unreachable subsystems
reach_hits = 0
unreach_hits = 0
iff_ok = True
for trial in range(30):
    n = int(rng.integers(2, 5))
    if trial % 2 == 0:
        # companion form: always reachable
        coeffs = rng.integers(-3, 4, size=n)
        A = sp.zeros(n, n)
        for i in range(n - 1):
            A[i, i + 1] = 1
        for j in range(n):
            A[n - 1, j] = int(coeffs[j])
        B = sp.zeros(n, 1)
        B[n - 1, 0] = 1
    else:
        # block-triangular with unreachable part: last state undriven
        A = sp.Matrix(rng.integers(-3, 4, size=(n, n)).tolist())
        for j in range(n - 1):
            A[n - 1, j] = 0
        B = sp.Matrix(rng.integers(-2, 3, size=(n, 1)).tolist())
        B[n - 1, 0] = 0
    single_reach = ctrb(A, B).rank() == n
    Abar, Bbar = combined(A, B)
    r = ctrb(Abar, Bbar).rank()
    reach_hits += int(single_reach)
    unreach_hits += int(not single_reach)
    if (r == n) != single_reach:
        iff_ok = False
    if Abar.shape[0] == 2 * n and Bbar.shape[1] == 1 and ctrb(Abar, Bbar).det() != 0:
        iff_ok = False  # single-input: W_r square, must be singular
c.check(
    "rank W_r = n iff subsystem reachable; det W_r = 0 for m=1",
    iff_ok and reach_hits > 5 and unreach_hits > 5,
    f"reachable={reach_hits}, unreachable={unreach_hits}",
)

# ---------------------------------------------------------------- 2. illustration matrix (exact)
A_il = sp.Matrix([[0, 1], [1, 0]])
B_il = sp.Matrix([[0], [1]])
Abar, Bbar = combined(A_il, B_il)
Wr_il = ctrb(Abar, Bbar)
Wr_claim = sp.Matrix([[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]])
c.check("illustration W_r matches claimed 4x4 matrix exactly", Wr_il == Wr_claim, f"computed={Wr_il.tolist()}")
c.check(
    "illustration rank W_r = 2 and single pendulum reachable (rank 2)",
    Wr_il.rank() == 2 and ctrb(A_il, B_il).rank() == 2,
    f"rank Wr={Wr_il.rank()}, rank W1={ctrb(A_il, B_il).rank()}",
)

# target (v, 0) is not in column space of W_r (exact): rank grows when appended
tgt = sp.Matrix([1, 0, 0, 0])
c.check(
    "target (v,0) with v != 0 not in range(W_r) (illustration, exact)",
    sp.Matrix.hstack(Wr_il, tgt).rank() == Wr_il.rank() + 1,
    "augmented rank increases",
)

# ---------------------------------------------------------------- 3. time simulation: x(0)=z(0) stays equal for any input
An = np.array([[0.0, 1.0], [1.0, 0.0]])
Bn = np.array([[0.0], [1.0]])


def make_u(seed):
    r = np.random.default_rng(seed)
    amps = r.normal(size=6)
    freqs = r.uniform(0.2, 5.0, size=6)
    phs = r.uniform(0, 2 * np.pi, size=6)
    return lambda t: float(np.sum(amps * np.sin(freqs * t + phs)))


max_dev = 0.0
for seed in range(5):
    u = make_u(seed)
    x0 = rng.normal(size=2)

    def f(t, s, square, u=u):
        x, z = s[:2], s[2:]
        uu = u(t) + square
        return np.concatenate([An @ x + Bn[:, 0] * uu, An @ z + Bn[:, 0] * uu])

    grid = np.linspace(0, 3.0, 301)
    # Restart at the known square-wave jump. A solver must not step across it.
    trajectories = []
    successes = []
    for method in ("RK45", "Radau"):
        initial = np.concatenate([x0, x0])
        trajectory = np.empty((4, len(grid)))
        for left, right, square in ((0.0, np.pi / 1.7, 3.0), (np.pi / 1.7, 3.0, -3.0)):
            segment = solve_ivp(lambda t, state, square=square: f(t, state, square),
                                (left, right), initial, method=method, dense_output=True,
                                rtol=1e-10, atol=1e-12, max_step=0.03)
            successes.append(segment.success)
            mask = (grid >= left) & (grid <= right)
            trajectory[:, mask] = segment.sol(grid[mask])
            initial = segment.y[:, -1]
        trajectories.append(trajectory)
    c.check(f"equal-start simulation {seed}: RK45/Radau success and agreement",
            all(successes) and np.allclose(*trajectories, rtol=1e-8, atol=1e-8))
    result = trajectories[0]
    dev = np.max(np.abs(result[:2] - result[2:])) / max(1.0, np.max(np.abs(result)))
    max_dev = max(max_dev, dev)
c.check("simulation: x(0)=z(0) => x(t)=z(t) for random inputs (rel dev < 1e-9)", max_dev < 1e-9, f"max rel dev={max_dev:.2e}")

# x(T)-z(T) = e^{AT}(x0-z0) regardless of input (non-equal start), random 3-state A
A3 = rng.normal(size=(3, 3))
B3 = rng.normal(size=(3, 2))
x0 = rng.normal(size=3)
z0 = rng.normal(size=3)
T = 1.5
errs = []
for seed in range(4):
    r2 = np.random.default_rng(100 + seed)
    K = r2.normal(size=(2, 4)) * 3

    def f3(t, s, K=K):
        x, z = s[:3], s[3:]
        uu = K @ np.array([np.sin(t), np.cos(2 * t), t, 1.0])
        return np.concatenate([A3 @ x + B3 @ uu, A3 @ z + B3 @ uu])

    grid = np.linspace(0, T, 151)
    sol = solve_ivp(f3, (0, T), np.concatenate([x0, z0]), method="RK45", t_eval=grid, rtol=1e-10, atol=1e-12)
    radau = solve_ivp(f3, (0, T), np.concatenate([x0, z0]), method="Radau", t_eval=grid, rtol=1e-10, atol=1e-12)
    c.check(f"unequal-start simulation {seed}: RK45/Radau success and agreement",
            sol.success and radau.success and np.allclose(sol.y, radau.y, rtol=1e-8, atol=1e-8))
    e_sim = sol.y[:3, -1] - sol.y[3:, -1]
    errs.append(np.max(np.abs(e_sim - expm(A3 * T) @ (x0 - z0))))
c.check("simulation: x(T)-z(T) = e^{AT}(x0-z0) independent of input", max(errs) < 1e-7, f"max err={max(errs):.2e}")

# ---------------------------------------------------------------- 4. attempt to reach (v,0) from origin by min-energy input: fails
# Finite-horizon Gramian of combined system (numerical) has rank n
A2 = np.array([[-1.0, 2.0], [0.5, -3.0]])
B2 = np.array([[1.0], [1.0]])
Ab = np.block([[A2, np.zeros((2, 2))], [np.zeros((2, 2)), A2]])
Bb = np.vstack([B2, B2])
ts = np.linspace(0, 2.0, 801)
Gs = np.array([expm(Ab * (2.0 - t)) @ Bb @ Bb.T @ expm(Ab * (2.0 - t)).T for t in ts])
G = np.trapezoid(Gs, ts, axis=0) if hasattr(np, "trapezoid") else np.trapz(Gs, ts, axis=0)
sv = np.linalg.svd(G, compute_uv=False)
c.check(
    "finite-horizon Gramian of combined system singular (rank 2 of 4)",
    sv[2] / sv[0] < 1e-10 and sv[1] / sv[0] > 1e-6,
    f"singular values={sv}",
)
xf = np.array([1.0, 0.0, 0.0, 0.0])
# best achievable via projection onto range(G): residual should be nonzero
coef, *_ = np.linalg.lstsq(G, xf, rcond=1e-10)
resid = np.linalg.norm(G @ coef - xf)
c.check("least-squares steering to (v,0): residual distance > 0.5 (unreachable)", resid > 0.5, f"residual={resid:.4f} (exp 1/sqrt2=0.7071)")

# ---------------------------------------------------------------- 5. limiting cases
# n = 1 scalar system: W_r = [[b, ab],[b, ab]] rank 1
a_s, b_s = sp.symbols("a b", nonzero=True)
Wr_s = ctrb(sp.Matrix([[a_s, 0], [0, a_s]]), sp.Matrix([[b_s], [b_s]]))
c.check("n=1 symbolic: det W_r = 0 identically, rank 1 for b != 0", sp.simplify(Wr_s.det()) == 0 and Wr_s.rank() == 1, f"W_r={Wr_s.tolist()}")
# B = 0: rank 0
Wr0 = ctrb(*combined(sp.Matrix([[1, 2], [3, 4]]), sp.zeros(2, 1)))
c.check("B=0 limiting case: rank W_r = 0", Wr0.rank() == 0, "")
# contrast: distinct subsystems (A, 2A-shifted) CAN be reachable -> rank test is discriminating
Ad = sp.diag(sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, 1], [4, 0]]))
Bd = sp.Matrix([0, 1, 0, 1])
c.check("control case: non-identical pendula give full rank 4 (test can detect reachability)", ctrb(Ad, Bd).rank() == 4, f"rank={ctrb(Ad, Bd).rank()}")
# dimension check: W_r shape 2n x 2nm
c.check("dimension: W_r is 2n x 2nm (n=3,m=2)", ctrb(*combined(sp.eye(3), sp.ones(3, 2))).shape == (6, 12), "")

c.finish()
