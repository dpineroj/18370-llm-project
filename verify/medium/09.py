"""Verify 1.9.medium: robust stabilizing set for P=1/(s-1), C=k, W2=2/(s+10), ||Delta||<=2 is k > 5/3."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import linalg

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.9.medium")
rng = np.random.default_rng(20261116)

K_STAR = 5.0 / 3.0

# ---------------------------------------------------------------- helpers
# Polynomials as numpy coefficient arrays (highest power first), possibly complex.
NP, DP = np.array([1.0]), np.array([1.0, -1.0])        # P = 1/(s-1)
NW, DW = np.array([2.0]), np.array([1.0, 10.0])        # W2 = 2/(s+10)


def nominal_poles(k):
    # 1 + k/(s-1) = 0  -> (s-1) + k
    return np.roots(np.polyadd(DP, k * NP))


def perturbed_charpoly(k, nd, dd):
    """Closed-loop characteristic polynomial of C=k with P_Delta = P*(1+W2*Delta),
    Delta = nd/dd. Product of all component denominators + k * numerator of P*(1+W2*Delta):
        dP*dW*dd + k*nP*(dW*dd + nW*nd)."""
    a = np.polymul(np.polymul(DP, DW), dd)
    b = k * np.polymul(NP, np.polyadd(np.polymul(DW, dd), np.polymul(NW, nd)))
    return np.polyadd(a, b)


def max_re_root(p):
    p = np.trim_zeros(np.asarray(p, dtype=complex), "f")
    if len(p) <= 1:
        return -np.inf
    return np.max(np.roots(p).real)


W_GRID = np.concatenate([[0.0], np.logspace(-5, 5, 200_000)])


def w2t_grid(k, w=W_GRID):
    s = 1j * w
    L = k / (s - 1)
    T = L / (1 + L)
    return np.abs(2 / (s + 10) * T)


def hinf_hamiltonian(A, B, C, D, tol=1e-12):
    """H-infinity norm of a stable system with D=0 by the Boyd-Balakrishnan-Bruinsma
    two-step algorithm: Hamiltonian imaginary-axis eigenvalues locate candidate
    frequencies, sigma_max is evaluated there exactly. Starts from a deliberately
    uninformed frequency (w=37) so it must discover the peak itself."""
    assert np.allclose(D, 0)
    n = A.shape[0]

    def sig(wv):
        G = C @ np.linalg.solve(1j * wv * np.eye(n) - A, B) + D
        return np.linalg.svd(G, compute_uv=False)[0]

    glb = sig(37.0)
    for _ in range(200):
        g = (1 + 2 * tol) * glb
        H = np.block([[A, (B @ B.T) / g**2], [-C.T @ C, -A.T]])
        ev = linalg.eigvals(H)
        scale = max(1.0, np.max(np.abs(ev)))
        im = np.sort(ev.imag[np.abs(ev.real) < 1e-6 * scale])
        if len(im) == 0:
            break
        cands = list(0.5 * (im[:-1] + im[1:])) + list(im)
        new = max(sig(wv) for wv in cands)
        if new <= glb * (1 + tol):
            break
        glb = new
    return glb


def w2t_ss(k):
    """State-space of W2*T built independently via series connection of
    T (closed loop of k/(s-1)) and W2 = 2/(s+10)."""
    # T: x1' = x1 + k(r - x1) = (1-k) x1 + k r ; y = x1
    # W2: x2' = -10 x2 + 2 y
    A = np.array([[1 - k, 0.0], [2.0, -10.0]])
    B = np.array([[k], [0.0]])
    C = np.array([[0.0, 1.0]])
    D = np.zeros((1, 1))
    return A, B, C, D


def admissible_numeric(k):
    poles_ok = np.all(nominal_poles(k).real < -1e-9)
    if not poles_ok:
        return False, np.nan
    n = np.max(w2t_grid(k))
    return 2 * n < 1, n


# ---------------------------------------------------------------- 1. exact symbolic analysis
s, w, k = sp.symbols("s w k", real=True)
x = sp.symbols("x", nonnegative=True)  # x = w^2
P = 1 / (s - 1)
W2 = 2 / (s + 10)
T = sp.cancel(P * k / (1 + P * k))
W2T = sp.cancel(W2 * T)
c.check("symbolic W2*T equals 2k/((s+10)(s+k-1))",
        sp.simplify(W2T - 2 * k / ((s + 10) * (s + k - 1))) == 0, f"W2T = {sp.factor(W2T)}")

# nominal pole
cl_den = sp.Poly(sp.numer(sp.together(1 + P * k)), s)
pole = sp.solve(cl_den.as_expr(), s)
c.check("nominal closed-loop pole is exactly 1 - k", pole == [1 - k], f"poles={pole}")

# |W2T(jw)|^2 as a function of x = w^2
mag2 = sp.simplify(sp.expand_complex(W2T.subs(s, sp.I * w) * sp.conjugate(W2T.subs(s, sp.I * w))))
mag2_x = sp.simplify(mag2.subs(w, sp.sqrt(x)))
expected_mag2 = 4 * k**2 / ((x + 100) * (x + (k - 1) ** 2))
c.check("|W2T(jw)|^2 == 4k^2/((w^2+100)(w^2+(k-1)^2))",
        sp.simplify(mag2_x - expected_mag2) == 0, f"mag2={sp.factor(mag2_x)}")
dmag = sp.factor(sp.diff(expected_mag2, x))
# derivative = -4k^2 (2x + 100 + (k-1)^2) / (...)^2  -> strictly negative for k != 0, x >= 0
neg_form = -4 * k**2 * (2 * x + 100 + (k - 1) ** 2) / ((x + 100) ** 2 * (x + (k - 1) ** 2) ** 2)
c.check("d|W2T|^2/d(w^2) == -4k^2(2w^2+100+(k-1)^2)/(...)^2 < 0 for k != 0 (peak at w=0)",
        sp.simplify(dmag - neg_form) == 0, f"d/dx = {dmag}")

kk = sp.symbols("kk", positive=True)
norm_expr = sp.sqrt(expected_mag2.subs({x: 0, k: kk}))
norm_expr = sp.simplify(norm_expr)
# for kk > 1 this is kk/(5(kk-1))
c.check("||W2T||_inf = k/(5(k-1)) for k > 1 (symbolic, at w=0)",
        sp.simplify((norm_expr - kk / (5 * (kk - 1))).subs(kk, 1 + sp.Symbol("e", positive=True))) == 0,
        f"norm={norm_expr}")

# exact endpoint
k_end = sp.Rational(5, 3)
val_end = sp.nsimplify(2 * sp.sqrt(expected_mag2.subs({x: 0, k: k_end})))
c.check("2||W2T||_inf at k=5/3 is exactly 1 (endpoint excluded by strict <)",
        sp.simplify(val_end - 1) == 0, f"value={val_end}")
sol = sp.solve(sp.Eq(2 * kk / (5 * (kk - 1)), 1), kk)
c.check("boundary equation 2k/(5(k-1)) = 1 has unique solution k = 5/3", sol == [k_end], f"sol={sol}")
ineq = sp.solve_univariate_inequality(2 * k / (5 * (k - 1)) < 1, k, relational=False)
adm_set = sp.Intersection(ineq, sp.Interval.open(1, sp.oo))
c.check("exact set {k>1} intersect {2k/(5(k-1))<1} == (5/3, oo)",
        adm_set == sp.Interval.open(k_end, sp.oo), f"set={adm_set}")
# beyond small-gain: values at k slightly above / below 5/3 exactly
for kv, want in [(sp.Rational(5, 3) + sp.Rational(1, 10**6), True), (sp.Rational(5, 3) - sp.Rational(1, 10**6), False)]:
    v = 2 * kv / (5 * (kv - 1))
    c.check(f"exact 2||W2T|| at k={kv} {'<' if want else '>'} 1", (v < 1) == want, f"value={sp.N(v, 12)}")

# ---------------------------------------------------------------- 2. numerical k sweep
k_sweep = np.unique(np.concatenate([
    np.linspace(-50, 50, 4001),
    np.linspace(0.5, 3.0, 2501),
    np.logspace(np.log10(3.0), 5, 400),
    -np.logspace(0, 5, 200),
]))
mismatch = []
adm_flags = []
for kv in k_sweep:
    ok_num, _ = admissible_numeric(kv)
    adm_flags.append(ok_num)
    claim = kv > K_STAR
    if abs(kv - K_STAR) < 1e-6 or abs(kv - 1) < 1e-6:
        continue
    if ok_num != claim:
        mismatch.append(kv)
c.check("dense k sweep (incl. negative k, up to 1e5): numeric admissibility == (k > 5/3)",
        len(mismatch) == 0, f"n={len(k_sweep)}, mismatches={mismatch[:5]}")
adm_flags = np.array(adm_flags)
runs = np.sum(np.diff(adm_flags.astype(int)) != 0)
first_adm = k_sweep[np.argmax(adm_flags)]
c.check("admissible region is a single connected interval (one transition) starting just above 5/3",
        runs == 1 and adm_flags[-1] and abs(first_adm - K_STAR) < 2e-3,
        f"transitions={runs}, first admissible k={first_adm:.6f}")

# grid norm vs closed form vs Hamiltonian
errs_grid, errs_ham = [], []
for kv in [1.01, 1.2, 1.5, K_STAR, 1.7, 2.0, 3.0, 7.5, 20.0, 1e3, 1e5]:
    closed = kv / (5 * (kv - 1))
    g = np.max(w2t_grid(kv))
    h = hinf_hamiltonian(*w2t_ss(kv))
    errs_grid.append(abs(g - closed) / closed)
    errs_ham.append(abs(h - closed) / closed)
    # argmax at w=0
c.check("dense-grid ||W2T||_inf matches k/(5(k-1)) (k>1)", max(errs_grid) < 1e-9, f"max rel err={max(errs_grid):.2e}")
c.check("Hamiltonian-bisection ||W2T||_inf matches k/(5(k-1)) (k>1)", max(errs_ham) < 1e-7, f"max rel err={max(errs_ham):.2e}")
argmax_ok = all(np.argmax(w2t_grid(kv)) == 0 for kv in [1.01, 1.5, 2.0, 10.0, 1e4])
c.check("grid argmax of |W2T(jw)| is w=0 for several k>1", argmax_ok, "")

# Hamiltonian-based admissibility just around 5/3
h_in = 2 * hinf_hamiltonian(*w2t_ss(K_STAR + 1e-3))
h_out = 2 * hinf_hamiltonian(*w2t_ss(K_STAR - 1e-3))
c.check("Hamiltonian: 2||W2T|| < 1 at 5/3+1e-3 and > 1 at 5/3-1e-3",
        h_in < 1 < h_out, f"in={h_in:.8f}, out={h_out:.8f}")

# ---------------------------------------------------------------- 3. direct robustness tests
def delta_family(n_random=1500):
    """Admissible Delta = nd/dd: stable, proper, ||Delta||_inf <= 2 (complex coefficients allowed)."""
    fam = []
    # real constants in [-2,2] and complex constants 2 e^{j th}
    for d in np.linspace(-2, 2, 81):
        fam.append((np.array([d], dtype=complex), np.array([1.0 + 0j])))
    for th in np.linspace(0, 2 * np.pi, 145, endpoint=False):
        fam.append((np.array([2 * np.exp(1j * th)]), np.array([1.0 + 0j])))
    for a in np.logspace(-3, 3, 61):
        for sg in [1, -1]:
            fam.append((np.array([sg * 2 * a], dtype=complex), np.array([1, a], dtype=complex)))      # low-pass
            fam.append((sg * 2 * np.array([1, -a], dtype=complex), np.array([1, a], dtype=complex)))  # all-pass
            fam.append((sg * 2 * np.array([1, 0], dtype=complex), np.array([1, a], dtype=complex)))   # high-pass
    # random stable first/second order, complex coefficients, scaled to norm 2
    wg = np.concatenate([[0.0], np.logspace(-4, 4, 4000)])
    wg = np.concatenate([-wg[::-1], wg])
    for _ in range(n_random):
        order = rng.integers(1, 3)
        poles = -np.abs(rng.lognormal(0, 1.5, order)) + 1j * rng.normal(0, 3, order)
        dd = np.poly(poles)
        nd = rng.normal(size=order + 1) + 1j * rng.normal(size=order + 1)
        resp = np.polyval(nd, 1j * wg) / np.polyval(dd, 1j * wg)
        nrm = hinf_complex(nd, dd, wg)
        nd = nd * (2.0 / nrm) * (1 - 1e-9)
        fam.append((nd, dd))
    return fam


def hinf_complex(nd, dd, wg):
    # grid estimate refined by local optimization over w (both signs since complex coeffs)
    from scipy.optimize import minimize_scalar
    mag = np.abs(np.polyval(nd, 1j * wg) / np.polyval(dd, 1j * wg))
    i = np.argmax(mag)
    best = mag[i]
    lo = wg[max(i - 1, 0)]
    hi = wg[min(i + 1, len(wg) - 1)]
    if hi > lo:
        r = minimize_scalar(lambda ww: -abs(np.polyval(nd, 1j * ww) / np.polyval(dd, 1j * ww)),
                            bounds=(lo, hi), method="bounded", options={"xatol": 1e-12})
        best = max(best, -r.fun)
    # high-frequency limit
    best = max(best, abs(nd[0] / dd[0]) if len(nd) == len(dd) else 0.0)
    return best


FAM = delta_family()
for kv in [K_STAR + 1e-3, K_STAR + 0.05, 2.0, 5.0, 50.0, 1e4]:
    worst = max(max_re_root(perturbed_charpoly(kv, nd, dd)) for nd, dd in FAM)
    c.check(f"k={kv:.6g} (inside): all {len(FAM)} admissible Delta keep perturbed loop stable",
            worst < 0, f"max Re(closed-loop pole)={worst:.3e}")

# just outside / at endpoint: find destabilizing admissible Delta
for kv in [K_STAR - 1e-3, 1.5, 1.2, 1.01]:
    worst = max(max_re_root(perturbed_charpoly(kv, nd, dd)) for nd, dd in FAM)
    c.check(f"k={kv:.6g} (outside, nominally stable): some admissible Delta destabilizes",
            worst > 0, f"max Re(closed-loop pole)={worst:.3e}")
# explicit: Delta = -2 at k slightly below 5/3 puts a pole in open RHP
p_m2 = perturbed_charpoly(K_STAR - 1e-3, np.array([-2.0]), np.array([1.0]))
c.check("Delta=-2 at k=5/3-1e-3 gives RHP pole", max_re_root(p_m2) > 0, f"roots={np.roots(p_m2)}")

# exact endpoint: Delta = -2 gives a pole exactly at s = 0 (not stable)
ks = sp.Rational(5, 3)
charp = sp.expand((s - 1) * (s + 10) + ks * ((s + 10) + 2 * (-2)))
roots_end = sp.solve(charp, s)
c.check("exact: at k=5/3, Delta=-2 (||Delta||=2) gives closed-loop pole at s=0 -> endpoint not robustly stable",
        0 in roots_end, f"charpoly={charp}, roots={roots_end}")

# k <= 1 and negative: nominal instability (Delta = 0 admissible)
bad = [kv for kv in np.concatenate([np.linspace(-100, 1, 1001), [1.0]])
       if max_re_root(perturbed_charpoly(kv, np.array([0.0]), np.array([1.0]))) < 0]
c.check("all k <= 1 (incl. negative) are nominally unstable (Delta=0 destabilizes)", len(bad) == 0, f"bad={bad[:5]}")

c.finish()
