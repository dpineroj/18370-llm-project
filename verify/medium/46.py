"""Verify 1.46.medium: C(sI-A)^{-1}B = (b1 s^{n-1}+...+bn)/lambda(s), b_k = sum_{j<k} a_j C A^{k-1-j} B (a0=1)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import signal
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.46.medium")
rng = np.random.default_rng(1246)
s = sp.symbols("s")


def claimed_b(A, B, C, a):
    """b_k from the claim, with a = [a1..an]."""
    n = A.shape[0]
    aa = np.concatenate([[1.0], a])
    b = []
    for k in range(1, n + 1):
        b.append(sum(aa[j] * (C @ np.linalg.matrix_power(A, k - 1 - j) @ B).item() for j in range(k)))
    return np.array(b)


def claimed_b_sym(A, B, C, a):
    n = A.shape[0]
    aa = [1] + list(a)
    return [sp.expand(sum(aa[j] * (C * A ** (k - 1 - j) * B)[0, 0] for j in range(k))) for k in range(1, n + 1)]


# ---------------------------------------------------------------- 1. fully symbolic A, B, C for n = 1, 2, 3
ok_sym = True
for n in (1, 2, 3):
    A = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"x{i}{j}"))
    B = sp.Matrix(n, 1, lambda i, j: sp.Symbol(f"b{i}"))
    C = sp.Matrix(1, n, lambda i, j: sp.Symbol(f"c{j}"))
    lam = sp.expand((s * sp.eye(n) - A).det(method="berkowitz"))
    a = sp.Poly(lam, s).all_coeffs()[1:]
    num_true = sp.expand((C * (s * sp.eye(n) - A).adjugate() * B)[0, 0])  # G = C adj(sI-A) B / det
    bs = claimed_b_sym(A, B, C, a)
    num_claim = sp.expand(sum(bs[k] * s ** (n - 1 - k) for k in range(n)))
    if sp.expand(num_true - num_claim) != 0:
        ok_sym = False
c.check("fully symbolic A,B,C (n=1,2,3): C adj(sI-A) B == sum b_k s^(n-k) exactly", ok_sym, "adjugate method, independent of resolvent identity")

# ---------------------------------------------------------------- 2. exact random integer instances n = 4..6
ok_exact = True
for n in (4, 5, 6):
    for _ in range(3):
        A = sp.Matrix(rng.integers(-4, 5, (n, n)).tolist())
        B = sp.Matrix(rng.integers(-3, 4, (n, 1)).tolist())
        C = sp.Matrix(rng.integers(-3, 4, (1, n)).tolist())
        lam = sp.expand((s * sp.eye(n) - A).det(method="berkowitz"))
        a = sp.Poly(lam, s).all_coeffs()[1:]
        bs = claimed_b_sym(A, B, C, a)
        # lambda(s)*C(sI-A)^{-1}B = C adj(sI-A) B is a polynomial of degree <= n-1, so agreement with the
        # claimed numerator at >= n distinct exact rational points proves identity. Use 2n+1 points.
        for s0 in [sp.Rational(p, 7) for p in range(-3 * n, 3 * n + 1, 3)]:
            lam0 = lam.subs(s, s0)
            if lam0 == 0:
                continue
            G0 = (C * (s0 * sp.eye(n) - A).LUsolve(B))[0, 0]
            num0 = sum(bs[k] * s0 ** (n - 1 - k) for k in range(n))
            if sp.nsimplify(G0 * lam0 - num0) != 0:
                ok_exact = False
c.check("exact integer instances n=4,5,6: lambda*C(sI-A)^{-1}B equals claimed numerator at 2n+1 exact rational points", ok_exact, "9 instances, exact QQ arithmetic")

# ---------------------------------------------------------------- 3. numeric: dense frequency grid vs direct resolvent
worst = 0.0
worst_ss2tf = 0.0
w = np.logspace(-3, 3, 100000)
for trial in range(200):
    n = int(rng.integers(1, 9))
    kind = trial % 3
    if kind == 0:
        A = rng.standard_normal((n, n))
    elif kind == 1:  # defective: single Jordan block similarity
        # (redraw Q until well conditioned: an ill-conditioned Q makes |A| ~ 1e4 and pure float roundoff
        #  in the power sums dominates; the exact defective case is covered symbolically in section 6)
        J = np.diag(np.full(n, rng.standard_normal())) + np.diag(np.ones(n - 1), 1)
        Q = rng.standard_normal((n, n))
        while np.linalg.cond(Q) > 50:
            Q = rng.standard_normal((n, n))
        A = Q @ J @ np.linalg.inv(Q)
    else:  # sparse integer, many zero coefficients / possibly uncontrollable
        A = rng.integers(-2, 3, (n, n)).astype(float)
    B = rng.standard_normal((n, 1))
    C = rng.standard_normal((1, n))
    a = np.poly(A)[1:]
    b = claimed_b(A, B, C, a)
    den_c = np.concatenate([[1.0], a])
    # direct resolvent solve at random complex points
    pts = rng.standard_normal(8) + 1j * rng.standard_normal(8) * 2
    Gc = np.polyval(b, pts) / np.polyval(den_c, pts)
    Gt = np.array([(C @ np.linalg.solve(sv * np.eye(n) - A, B)).item() for sv in pts])
    worst = max(worst, np.max(np.abs(Gc - Gt) / (1 + np.abs(Gt))))
    if trial < 10:
        # dense j-omega grid: batched solve of (jwI - A) X = B
        M = (1j * w)[:, None, None] * np.eye(n)[None] - A[None]
        X = np.linalg.solve(M, np.broadcast_to(B, (len(w), n, 1)))
        Gt = (C[None] @ X).ravel()
        dw = np.polyval(den_c, 1j * w)
        Gc = np.polyval(b, 1j * w) / dw
        mask = np.abs(dw) > 1e-6
        worst = max(worst, np.max(np.abs(Gc[mask] - Gt[mask]) / (1 + np.abs(Gt[mask]))))
    # scipy ss2tf coefficients
    numr, denr = signal.ss2tf(A, B, C, np.zeros((1, 1)))
    numr = numr.ravel()[-n:]
    worst_ss2tf = max(worst_ss2tf, np.max(np.abs(numr - b)) / (1 + np.max(np.abs(b))))
c.check("200 random A (incl. defective, integer): claimed G == C(sI-A)^{-1}B at random points and 1e5-point jw grid", worst < 1e-7, f"worst rel err {worst:.2e}")
c.check("numerator coefficients match scipy.signal.ss2tf", worst_ss2tf < 1e-6, f"worst rel err {worst_ss2tf:.2e}")

# ---------------------------------------------------------------- 4. Markov parameter (Laurent series) check
# G(s) = sum_k CA^k B s^{-(k+1)}; polynomial identity: num(s) == lambda(s) * sum_{k} h_k s^{-(k+1)} truncated.
# Equivalent: lower-triangular Toeplitz convolution of (1,a1..) with (h0,h1..) gives b.
ok_markov = True
for _ in range(50):
    n = int(rng.integers(1, 7))
    A = rng.standard_normal((n, n)); B = rng.standard_normal((n, 1)); C = rng.standard_normal((1, n))  # noqa: E702
    a = np.poly(A)[1:]
    b = claimed_b(A, B, C, a)
    # independent: get Markov params from impulse response derivatives via expm series isn't needed; use long division of claimed tf
    # and compare to C A^k B for k up to 2n (beyond n checks consistency with Cayley-Hamilton too)
    den = np.concatenate([[1.0], a])
    h = []
    rem = np.concatenate([b, np.zeros(2 * n)])
    # series division b(s)/den(s) in powers of 1/s
    q = np.zeros(2 * n)
    r = rem.copy()
    for k in range(2 * n):
        q[k] = r[k]
        r[k:k + n + 1] -= q[k] * den
    h = [(C @ np.linalg.matrix_power(A, k) @ B).item() for k in range(2 * n)]
    if not np.allclose(q, h, rtol=1e-7, atol=1e-7 * (1 + np.max(np.abs(h)))):
        ok_markov = False
c.check("series expansion of claimed G in 1/s reproduces Markov parameters CA^kB for k<2n", ok_markov, "50 random systems")

# ---------------------------------------------------------------- 5. time-domain impulse response
n = 4
A = rng.standard_normal((n, n)) - 1.2 * np.eye(n)
B = rng.standard_normal((n, 1)); C = rng.standard_normal((1, n))  # noqa: E702
a = np.poly(A)[1:]
b = claimed_b(A, B, C, a)
tt = np.linspace(0, 6, 601)
sol = solve_ivp(lambda t, x: A @ x, (0, 6), B.ravel(), t_eval=tt, rtol=1e-11, atol=1e-13)
y_ss = (C @ sol.y).ravel()
_, y_tf = signal.impulse((b, np.concatenate([[1.0], a])), T=tt)
c.check("impulse response of claimed TF equals simulated C e^{At} B", np.max(np.abs(y_ss - y_tf)) < 1e-6 * (1 + np.max(np.abs(y_ss))), f"max err {np.max(np.abs(y_ss - y_tf)):.2e}")

# ---------------------------------------------------------------- 6. limiting / special cases
x, bb, cc = sp.symbols("x bb cc")
n1 = claimed_b_sym(sp.Matrix([[x]]), sp.Matrix([[bb]]), sp.Matrix([[cc]]), [-x])
c.check("limit n=1: G = cb/(s - alpha), b1 = CB", sp.simplify(n1[0] / (s - x) - cc * bb / (s - x)) == 0, str(n1))
# nilpotent A: lambda = s^n, b_k = CA^{k-1}B, G = sum CA^kB / s^{k+1}
N = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
Bn = sp.Matrix([[1], [2], [3]]); Cn = sp.Matrix([[4, 5, 6]])  # noqa: E702
Gt = sp.cancel((Cn * (s * sp.eye(3) - N).inv() * Bn)[0, 0])
bn = claimed_b_sym(N, Bn, Cn, [0, 0, 0])
c.check("limit nilpotent A (lambda=s^n): claimed G matches exactly", sp.cancel(Gt - (bn[0] * s**2 + bn[1] * s + bn[2]) / s**3) == 0, f"b={bn}, G={Gt}")
# exact defective A: Jordan block (eigenvalue 2, size 4) under a unimodular integer similarity
Jd = sp.Matrix(4, 4, lambda i, j: 2 if i == j else (1 if j == i + 1 else 0))
Qd = sp.Matrix([[1, 2, 0, 1], [0, 1, 3, 0], [0, 0, 1, -2], [0, 0, 0, 1]]) * sp.Matrix([[1, 0, 0, 0], [1, 1, 0, 0], [-2, 1, 1, 0], [3, 0, 2, 1]])
Ad = Qd * Jd * Qd.inv()
Bd = sp.Matrix([[1], [-1], [2], [0]]); Cd = sp.Matrix([[3, 0, -1, 1]])  # noqa: E702
lamd = sp.expand((s * sp.eye(4) - Ad).det())
ad = sp.Poly(lamd, s).all_coeffs()[1:]
bd = claimed_b_sym(Ad, Bd, Cd, ad)
Gd = sp.cancel((Cd * (s * sp.eye(4) - Ad).inv() * Bd)[0, 0])
c.check("exact defective A (4x4 Jordan block, lambda=(s-2)^4): claimed G matches exactly",
        sp.cancel(Gd - sum(bd[k] * s ** (3 - k) for k in range(4)) / lamd) == 0 and sp.expand(lamd - (s - 2) ** 4) == 0,
        f"b={bd}")
# companion/controllable canonical form: numerator coefficients should read off C directly (reversed)
a_c = [3, -2, 5]
Ac = sp.Matrix([[-3, 2, -5], [1, 0, 0], [0, 1, 0]])
Bc = sp.Matrix([[1], [0], [0]]); Cc = sp.Matrix([[7, -1, 4]])  # noqa: E702
bc = claimed_b_sym(Ac, Bc, Cc, a_c)
c.check("special case reachable canonical form: b == C entries", bc == [7, -1, 4], f"b={bc}")
# B in nullspace-ish case: CB = 0 gives relative degree >= 2
A = rng.standard_normal((4, 4)); C = rng.standard_normal((1, 4)); B = np.linalg.svd(C)[2][-1].reshape(4, 1)  # noqa: E702
b = claimed_b(A, B, C, np.poly(A)[1:])
sv = 1e4
Gt = (C @ np.linalg.solve(sv * np.eye(4) - A, B)).item()
c.check("CB = 0 => b1 = 0 and G ~ CAB/s^2 at large s", abs(b[0]) < 1e-12 and abs(Gt * sv**2 - (C @ A @ B).item()) < 1e-2 * (1 + abs((C @ A @ B).item())), f"b1={b[0]:.1e}, s^2G={Gt * sv**2:.4f}, CAB={(C @ A @ B).item():.4f}")

# ---------------------------------------------------------------- 7. units: time scaling A->kA, B->kB  => a_j -> k^j a_j, b_j -> k^j b_j
k = 3.7
A = rng.standard_normal((5, 5)); B = rng.standard_normal((5, 1)); C = rng.standard_normal((1, 5))  # noqa: E702
a1 = np.poly(A)[1:]; b1 = claimed_b(A, B, C, a1)  # noqa: E702
a2 = np.poly(k * A)[1:]; b2 = claimed_b(k * A, k * B, C, a2)  # noqa: E702
pw = k ** np.arange(1, 6)
c.check("units: a_j carry 1/time^j and b_j carry 1/time^j under time rescaling", np.allclose(a2, pw * a1, rtol=1e-9) and np.allclose(b2, pw * b1, rtol=1e-8), f"max dev {np.max(np.abs(b2 - pw * b1)):.1e}")

c.finish()
