"""Verify 1.30.medium: discrete-time solution formula, |lambda|<1 stability, M e^{i phi} = C(e^{iw}I-A)^{-1}B + D, Jacobian linearization."""

import pathlib
import sys

import mpmath
import numpy as np
import sympy as sp
from scipy import signal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.30.medium")
rng = np.random.default_rng(1230)


mpmath.mp.dps = 80


def mp_pow(M, k):
    """Matrix power by repeated squaring in mpmath."""
    R = mpmath.eye(M.rows)
    P = M
    while k:
        if k & 1:
            R = R * P
        P = P * P
        k >>= 1
    return R


def rand_stable(n, rho=0.9):
    """Random real A with spectral radius exactly rho (scaled)."""
    A = rng.standard_normal((n, n))
    r = max(abs(np.linalg.eigvals(A)))
    return A * (rho / r)


# ---------------------------------------------------------------- (a) solution formula
worst = 0.0
for trial in range(200):
    n, m, p = rng.integers(1, 5), rng.integers(1, 4), rng.integers(1, 4)
    A = rng.standard_normal((n, n)) * rng.uniform(0.2, 1.3)
    B = rng.standard_normal((n, m))
    C = rng.standard_normal((p, n))
    D = rng.standard_normal((p, m))
    K = 25
    u = rng.standard_normal((K + 1, m))
    x = rng.standard_normal(n)
    x0 = x.copy()
    ys = []
    for k in range(K + 1):
        ys.append(C @ x + D @ u[k])
        x = A @ x + B @ u[k]
    for k in range(K + 1):
        yf = C @ np.linalg.matrix_power(A, k) @ x0 + D @ u[k]
        for j in range(k):
            yf = yf + C @ np.linalg.matrix_power(A, k - 1 - j) @ B @ u[j]
        err = np.max(np.abs(yf - ys[k])) / (1 + np.max(np.abs(ys[k])))
        worst = max(worst, err)
c.check("(a) formula matches recursive simulation, 200 random systems, k<=25", worst < 1e-9,
        f"max rel err {worst:.2e}")

# exact symbolic check for generic 2x2 symbols, k = 0..4
a = sp.Matrix(2, 2, sp.symbols("a0:4"))
b = sp.Matrix(2, 1, sp.symbols("b0:2"))
cc = sp.Matrix(1, 2, sp.symbols("c0:2"))
d = sp.Symbol("d")
us = sp.symbols("u0:5")
xs = sp.Matrix(2, 1, sp.symbols("x0:2"))
xk = xs
sym_ok = True
for k in range(5):
    y_rec = (cc * xk)[0] + d * us[k]
    y_form = (cc * a**k * xs)[0] + d * us[k] + sum(((cc * a**(k - 1 - j) * b)[0] * us[j] for j in range(k)), sp.Integer(0))
    if sp.expand(y_rec - y_form) != 0:
        sym_ok = False
    xk = a * xk + b * us[k]
c.check("(a) exact symbolic identity for generic 2x2 system, k=0..4", sym_ok, "sympy expand difference == 0")

# ---------------------------------------------------------------- (b) stability iff |lambda|<1
# sufficiency: random stable incl. non-diagonalizable Jordan blocks near the unit circle
suff_ok = True
details = []
for trial in range(150):
    n = int(rng.integers(1, 6))
    rho = rng.choice([0.5, 0.9, 0.99, 0.999]) if trial % 3 else 0.0
    kbig = 200000 if rho >= 0.999 else 20000
    if trial % 2 == 0:
        # Jordan block with eigenvalue rho (or -rho), conjugated by random S.
        # Defective matrices are ill-conditioned in double precision, so use 80-digit mpmath.
        lam = mpmath.mpf(rho) * int(rng.choice([-1, 1]))
        sup = rng.uniform(0.5, 5.0)
        J = mpmath.matrix(n, n)
        for i in range(n):
            J[i, i] = lam
            if i + 1 < n:
                J[i, i + 1] = mpmath.mpf(sup)
        S = mpmath.matrix((rng.standard_normal((n, n)) + 2 * np.eye(n)).tolist())
        A = S * J * mpmath.inverse(S)
        nrm = float(mpmath.mnorm(mp_pow(A, kbig), 1))
    else:
        A = rand_stable(n, rho if rho > 0 else 0.3)
        if max(abs(np.linalg.eigvals(A))) >= 1:
            continue
        nrm = np.linalg.norm(np.linalg.matrix_power(A, kbig))
    if not nrm < 1e-6:
        suff_ok = False
        details.append((n, rho, nrm))
c.check("(b) sufficiency: A^k -> 0 for 150 random stable A incl. Jordan blocks with |lambda| up to 0.999",
        suff_ok, f"failures {details[:3]}")

# exact symbolic: Jordan block lambda=9/10 size 3, A^k entries -> 0
kk = sp.Symbol("k", positive=True, integer=True)
lamr = sp.Rational(9, 10)
Jsym = sp.Matrix([[lamr, 1, 0], [0, lamr, 1], [0, 0, lamr]])
entry = sp.binomial(kk, 2) * lamr**(kk - 2)  # (1,3) entry of J^k
lim = sp.limit(entry, kk, sp.oo)
direct = (Jsym**30)[0, 2] - entry.subs(kk, 30)
c.check("(b) exact: Jordan block J^k (1,3)-entry binom(k,2) lam^(k-2) matches and -> 0",
        lim == 0 and direct == 0, f"limit={lim}, J^30 check diff={direct}")

# necessity: eigenvalue on/outside unit circle -> some real x0 fails
cases = {
    "rotation |lam|=1": np.array([[np.cos(0.7), -np.sin(0.7)], [np.sin(0.7), np.cos(0.7)]]),
    "lam=1": np.array([[1.0, 0.0], [0.0, 0.5]]),
    "lam=-1": np.array([[-1.0, 0.0], [0.3, 0.2]]),
    "Jordan lam=1": np.array([[1.0, 1.0], [0.0, 1.0]]),
    "complex |lam|=1.01": 1.01 * np.array([[np.cos(2.0), -np.sin(2.0)], [np.sin(2.0), np.cos(2.0)]]),
}
nec_ok = True
nec_det = []
for name, A in cases.items():
    w, V = np.linalg.eig(A)
    i = int(np.argmax(abs(w)))
    v = V[:, i]
    cand = [np.real(v), np.imag(v)]
    tails = []
    for x0 in cand:
        if np.linalg.norm(x0) < 1e-12:
            continue
        tails.append(np.linalg.norm(np.linalg.matrix_power(A, 5000) @ x0))
    # real or imaginary part must give a non-vanishing solution
    best = max(tails) if tails else 0.0
    nec_det.append(f"{name}:{best:.2f}")
    if not best > 0.1:
        nec_ok = False
c.check("(b) necessity: for |lambda|>=1, Re v or Im v gives x[5000] not -> 0", nec_ok, ", ".join(nec_det))

# brute: random A with spectral radius in [1,1.2] never converges for random x0
nc_ok = True
for trial in range(100):
    n = int(rng.integers(1, 5))
    A = rand_stable(n, rng.uniform(1.0, 1.2))
    x0 = rng.standard_normal(n)
    if np.linalg.norm(np.linalg.matrix_power(A, 3000) @ x0) < 1e-3:
        nc_ok = False
c.check("(b) random A with rho(A) in [1,1.2]: generic x0 does not converge", nc_ok, "100 trials")

# ---------------------------------------------------------------- (c) frequency response by simulation
def tf_eval(A, B, C, D, z):
    """Evaluate G(z) via scipy ss2tf polynomials (independent of the resolvent formula)."""
    num, den = signal.ss2tf(A, B, C, D)
    return np.polyval(num[0], z) / np.polyval(den, z)


worst_sim = 0.0
worst_tf = 0.0
for trial in range(60):
    n = int(rng.integers(1, 5))
    rho = [0.3, 0.7, 0.9][trial % 3]
    A = rand_stable(n, rho)
    B = rng.standard_normal((n, 1))
    C = rng.standard_normal((1, n))
    D = rng.standard_normal((1, 1))
    omega = [1e-3 + 0.01, 0.5, 1.5, 3.0, np.pi - 0.01][trial % 5]
    Ksim = 3000
    x = rng.standard_normal(n) * 5
    y = np.zeros(Ksim)
    for k in range(Ksim):
        uk = np.sin(omega * k)
        y[k] = (C @ x)[0] + D[0, 0] * uk
        x = A @ x + B[:, 0] * uk
    ks = np.arange(Ksim - 800, Ksim)
    Mreg = np.column_stack([np.sin(omega * ks), np.cos(omega * ks)])
    coef, *_ = np.linalg.lstsq(Mreg, y[ks], rcond=None)
    # y ~ M sin(wk+phi) = M cos(phi) sin(wk) + M sin(phi) cos(wk)
    Mphi_sim = coef[0] + 1j * coef[1]
    z = np.exp(1j * omega)
    G_claim = (C @ np.linalg.solve(z * np.eye(n) - A, B))[0, 0] + D[0, 0]
    G_tf = tf_eval(A, B, C, D, z)
    worst_sim = max(worst_sim, abs(Mphi_sim - G_claim) / (1 + abs(G_claim)))
    worst_tf = max(worst_tf, abs(G_tf - G_claim) / (1 + abs(G_claim)))
c.check("(c) simulated steady-state M e^{i phi} (LS fit of tail) equals C(e^{iw}I-A)^{-1}B+D",
        worst_sim < 1e-6, f"max rel err {worst_sim:.2e} over 60 systems, w in (0.011, pi-0.01)")
c.check("(c) resolvent formula equals transfer-function polynomial evaluation (ss2tf)",
        worst_tf < 1e-8, f"max rel err {worst_tf:.2e}")

# check the residual y - M sin(wk+phi) actually -> 0 (not only a fit)
A = rand_stable(3, 0.8)
B = rng.standard_normal((3, 1))
C = rng.standard_normal((1, 3))
D = np.array([[0.4]])
omega = 1.1
G = (C @ np.linalg.solve(np.exp(1j * omega) * np.eye(3) - A, B))[0, 0] + D[0, 0]
M, phi = abs(G), np.angle(G)
x = np.array([10.0, -7.0, 3.0])
res = []
for k in range(400):
    uk = np.sin(omega * k)
    res.append(abs((C @ x)[0] + D[0, 0] * uk - M * np.sin(omega * k + phi)))
    x = A @ x + B[:, 0] * uk
c.check("(c) |y[k] - M sin(wk+phi)| decays to ~0 from a large initial state",
        res[0] > 1e-2 and max(res[-50:]) < 1e-10, f"res[0]={res[0]:.3f}, tail max={max(res[-50:]):.2e}")

# sign convention: a wrong sign (e^{-iw}) or conjugate would fail
Gwrong = (C @ np.linalg.solve(np.exp(-1j * omega) * np.eye(3) - A, B))[0, 0] + D[0, 0]
c.check("(c) discriminating: conjugate e^{-iw} formula is NOT the steady state (test has power)",
        abs(Gwrong - G) > 1e-3, f"|G(e^-iw)-G(e^iw)|={abs(Gwrong - G):.3f}")

# limiting case A = 0: y[k] = C B u[k-1] + D u[k] -> G = CB e^{-iw} + D
n = 2
B0 = rng.standard_normal((n, 1))
C0 = rng.standard_normal((1, n))
D0 = 0.3
omega = 2.2
G0_claim = (C0 @ np.linalg.solve(np.exp(1j * omega) * np.eye(n), B0))[0, 0] + D0
G0_direct = (C0 @ B0)[0, 0] * np.exp(-1j * omega) + D0
c.check("(c) limit A=0: G = CB e^{-iw} + D (pure one-step delay)", abs(G0_claim - G0_direct) < 1e-12,
        f"{G0_claim:.6f} vs {G0_direct:.6f}")

# limiting case omega -> 0: DC gain matches constant-input steady state
A = rand_stable(3, 0.85)
B = rng.standard_normal((3, 1))
C = rng.standard_normal((1, 3))
D = np.array([[0.2]])
x = np.zeros(3)
for k in range(2000):
    x = A @ x + B[:, 0]
yss = (C @ x)[0] + D[0, 0]
Geps = (C @ np.linalg.solve(np.exp(1j * 1e-7) * np.eye(3) - A, B))[0, 0] + D[0, 0]
c.check("(c) limit w->0: G(e^{iw}) -> step steady state C(I-A)^{-1}B+D found by simulation",
        abs(Geps - yss) < 1e-5, f"G(e^i1e-7)={Geps:.6f}, sim={yss:.6f}")

# key identity exact
zs = sp.Symbol("z")
As = sp.Matrix([[sp.Rational(1, 2), 1], [sp.Rational(-1, 3), sp.Rational(1, 5)]])
R = (zs * sp.eye(2) - As).inv()
idm = sp.simplify(As * R + sp.eye(2) - zs * R)
c.check("(c) exact identity A(zI-A)^{-1}+I = z(zI-A)^{-1}", idm == sp.zeros(2, 2), str(idm))

# uniqueness: sin(wk+psi) cannot -> 0 for 0<w<pi (max of two consecutive |s| bounded below)
minmax = np.inf
for omega in np.linspace(1e-3, np.pi - 1e-3, 400):
    for psi in np.linspace(0, 2 * np.pi, 200):
        ks = np.arange(0, 2)
        val = np.max(np.abs(np.sin(omega * ks + psi)))
        minmax = min(minmax, val)
c.check("(c) uniqueness: max(|s_k|,|s_k+1|) > 0 for all w in (0,pi), psi (no vanishing sinusoid)",
        minmax > 0, f"min over grid = {minmax:.2e}")

# MIMO units/dimension sanity: G is p x m
A = rand_stable(4, 0.6)
B = rng.standard_normal((4, 2))
C = rng.standard_normal((3, 4))
D = rng.standard_normal((3, 2))
Gm = C @ np.linalg.solve(np.exp(0.4j) * np.eye(4) - A, B) + D
c.check("(c) dimension sanity: G(e^{iw}) is p x m (3x2) for p=3 outputs, m=2 inputs", Gm.shape == (3, 2),
        f"shape {Gm.shape}")

# ---------------------------------------------------------------- (d) linearization
x1, x2, uu = sp.symbols("x1 x2 u")
h_ = sp.Rational(1, 10)
f_sym = sp.Matrix([x1 + h_ * x2, x2 + h_ * (-sp.sin(x1) - sp.Rational(1, 2) * x2 + uu**3 / 3 + uu)])
g_sym = sp.Matrix([x1**2 + sp.cos(uu) * x2 + uu**2])
ue = sp.Rational(1, 2)
x1e = sp.asin(ue**3 / 3 + ue)
xe = {x1: x1e, x2: 0, uu: ue}
eq_res = sp.simplify(f_sym.subs(xe) - sp.Matrix([x1e, 0]))
c.check("(d) chosen point is an equilibrium of the nonlinear map (exact)", eq_res == sp.zeros(2, 1), str(eq_res))

Aj = np.array(f_sym.jacobian([x1, x2]).subs(xe).evalf(), dtype=float)
Bj = np.array(f_sym.jacobian([uu]).subs(xe).evalf(), dtype=float)
Cj = np.array(g_sym.jacobian([x1, x2]).subs(xe).evalf(), dtype=float)
Dj = np.array(g_sym.jacobian([uu]).subs(xe).evalf(), dtype=float)
ff = sp.lambdify((x1, x2, uu), f_sym, "numpy")
gg = sp.lambdify((x1, x2, uu), g_sym, "numpy")
xe_n = np.array([float(x1e), 0.0])
ue_n = float(ue)

# finite-difference Jacobians (independent of sympy differentiation)
eps = 1e-6
fd_A = np.column_stack([(np.ravel(ff(*(xe_n + eps * e), ue_n)) - np.ravel(ff(*(xe_n - eps * e), ue_n))) / (2 * eps)
                        for e in np.eye(2)])
fd_B = ((np.ravel(ff(*xe_n, ue_n + eps)) - np.ravel(ff(*xe_n, ue_n - eps))) / (2 * eps)).reshape(2, 1)
fd_C = np.column_stack([(np.ravel(gg(*(xe_n + eps * e), ue_n)) - np.ravel(gg(*(xe_n - eps * e), ue_n))) / (2 * eps)
                        for e in np.eye(2)])
fd_D = ((np.ravel(gg(*xe_n, ue_n + eps)) - np.ravel(gg(*xe_n, ue_n - eps))) / (2 * eps)).reshape(1, 1)
jerr = max(np.max(abs(Aj - fd_A)), np.max(abs(Bj - fd_B)), np.max(abs(Cj - fd_C)), np.max(abs(Dj - fd_D)))
c.check("(d) symbolic Jacobians match central finite differences", jerr < 1e-7, f"max err {jerr:.2e}")

# one-step remainder is o(eps): ratio r(eps)/eps -> 0
dxdir = np.array([0.7, -0.4])
dudir = 0.5
ratios = []
for e in [1e-1, 1e-2, 1e-3, 1e-4]:
    dx, du = e * dxdir, e * dudir
    rf = np.ravel(ff(*(xe_n + dx), ue_n + du)) - xe_n - Aj @ dx - Bj[:, 0] * du
    ye = np.ravel(gg(*xe_n, ue_n))
    rh = np.ravel(gg(*(xe_n + dx), ue_n + du)) - ye - Cj @ dx - Dj[:, 0] * du
    ratios.append((np.linalg.norm(rf) + np.linalg.norm(rh)) / e)
c.check("(d) remainder r_f, r_h = o(||(dx,du)||): ratio/eps decreases ~10x per decade",
        ratios[-1] < 1e-3 and all(ratios[i + 1] < 0.2 * ratios[i] for i in range(3)),
        "ratios " + ", ".join(f"{r:.2e}" for r in ratios))

# multi-step simulation: nonlinear vs linear perturbation model, error O(eps^2)
def sim_err(e):
    rng2 = np.random.default_rng(7)
    dus = e * rng2.standard_normal(40)
    x = xe_n + e * dxdir
    dx = e * dxdir
    ye = np.ravel(gg(*xe_n, ue_n))[0]
    err = 0.0
    scale = 0.0
    for k in range(40):
        y_nl = np.ravel(gg(*x, ue_n + dus[k]))[0]
        dy_lin = (Cj @ dx)[0] + Dj[0, 0] * dus[k]
        err = max(err, abs((y_nl - ye) - dy_lin))
        scale = max(scale, abs(dy_lin))
        x = np.ravel(ff(*x, ue_n + dus[k]))
        dx = Aj @ dx + Bj[:, 0] * dus[k]
    return err, scale


e1, s1 = sim_err(1e-2)
e2, s2 = sim_err(1e-3)
c.check("(d) 40-step nonlinear vs linearized output: error scales ~eps^2 (ratio ~100 per decade)",
        40 < e1 / e2 < 250 and e2 / s2 < 1e-2, f"err(1e-2)={e1:.2e}, err(1e-3)={e2:.2e}, ratio={e1 / e2:.1f}")

# discriminating: dropping D (or using wrong-point Jacobian) gives first-order error
dx, du = 1e-3 * dxdir, 1e-3 * dudir
ye = np.ravel(gg(*xe_n, ue_n))
rh_noD = np.ravel(gg(*(xe_n + dx), ue_n + du)) - ye - Cj @ dx
c.check("(d) discriminating: omitting D = h_u leaves O(eps) error (D nonzero here)",
        np.linalg.norm(rh_noD) / 1e-3 > 0.1, f"|r|/eps without D = {np.linalg.norm(rh_noD) / 1e-3:.3f}")

c.finish()
