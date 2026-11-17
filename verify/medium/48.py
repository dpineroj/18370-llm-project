"""Verify 1.48.medium: a pole-zero cancellation in PC makes the closed-loop r->y realization non-minimal
(not both reachable and observable), but typically only one property fails; examples
P=1/(s+1), C=(s+1)/s (observable, not reachable) and P=(s+1)/(s(s+2)), C=1/(s+1) (reachable, not observable)."""

import pathlib
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.48.medium")
s = sp.symbols("s")

# ---------------------------------------------------------------- exact Fraction linear algebra helpers


def fm(M):
    return [[F(x) for x in row] for row in M]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def rank(M):
    M = [row[:] for row in M]
    r = 0
    rows, cols = len(M), len(M[0])
    for col in range(cols):
        piv = next((i for i in range(r, rows) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(rows):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    return r


def ctrb(A, B):
    n = len(A)
    cols = [B]
    for _ in range(n - 1):
        cols.append(matmul(A, cols[-1]))
    return [[cols[j][i][0] for j in range(n)] for i in range(n)]


def obsv(A, C):
    n = len(A)
    rows = [C]
    for _ in range(n - 1):
        rows.append(matmul(rows[-1], A))
    return [r[0] for r in rows]


def hankel_rank(A, B, C):
    """McMillan degree from the rank of the n x n Hankel matrix of Markov parameters C A^k B."""
    n = len(A)
    mk = []
    v = B
    for _ in range(2 * n):
        mk.append(matmul(C, v)[0][0])
        v = matmul(A, v)
    H = [[mk[i + j] for j in range(n)] for i in range(n)]
    return rank(H)


def charpoly(A):
    """Faddeev-LeVerrier, exact; returns coefficients highest power first (monic)."""
    n = len(A)
    Id = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    coeffs = [F(1)]
    M = [[F(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        AM = matmul(A, M)
        M = [[AM[i][j] + coeffs[-1] * Id[i][j] for j in range(n)] for i in range(n)]
        AM = matmul(A, M)
        ck = -sum(AM[i][i] for i in range(n)) / k
        coeffs.append(ck)
    return coeffs


def pmul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def padd(a, b):
    n = max(len(a), len(b))
    a = [F(0)] * (n - len(a)) + list(a)
    b = [F(0)] * (n - len(b)) + list(b)
    return [x + y for x, y in zip(a, b)]


def from_roots(roots, k=1):
    p = [F(k)]
    for r in roots:
        p = pmul(p, [F(1), F(-r)])
    return p


def ccf(num, den):
    """Controllable canonical realization of num/den (den monic, deg num <= deg den). Returns A,B,C,D."""
    n = len(den) - 1
    num = [F(0)] * (n + 1 - len(num)) + list(num)
    D = num[0]
    rem = [x - D * y for x, y in zip(num, den)][1:]  # strictly proper remainder, highest power first
    a = den[1:]
    A = [[F(0)] * n for _ in range(n)]
    for i in range(n - 1):
        A[i][i + 1] = F(1)
    A[n - 1] = [-a[n - 1 - j] for j in range(n)]
    B = [[F(0)] for _ in range(n - 1)] + [[F(1)]]
    C = [[rem[n - 1 - j] for j in range(n)]]
    return A, B, C, D


def closed_loop(AP, BP, CP, AC, BC, CC, DC):
    nP, nC = len(AP), len(AC)
    BPDCCP = matmul([[x * DC for x in r] for r in BP], CP)
    BPCC = matmul(BP, CC)
    BCCP = matmul(BC, CP)
    A = [[AP[i][j] - BPDCCP[i][j] for j in range(nP)] + [BPCC[i][j] for j in range(nC)] for i in range(nP)]
    A += [[-BCCP[i][j] for j in range(nP)] + [AC[i][j] for j in range(nC)] for i in range(nC)]
    B = [[BP[i][0] * DC] for i in range(nP)] + [[BC[i][0]] for i in range(nC)]
    C = [CP[0] + [F(0)] * nC]
    return A, B, C


def tf_sym(A, B, C, D=0):
    A, B, C = sp.Matrix(A), sp.Matrix(B), sp.Matrix(C)
    return sp.cancel((C * (s * sp.eye(A.shape[0]) - A).LUsolve(B))[0] + D)


# ---------------------------------------------------------------- Example 1
AP1, BP1, CP1 = fm([[-1]]), fm([[1]]), fm([[1]])
AC1, BC1, CC1, DC1 = fm([[0]]), fm([[1]]), fm([[1]]), F(1)
c.check("Ex1 plant realization gives 1/(s+1)", sp.simplify(tf_sym(AP1, BP1, CP1) - 1 / (s + 1)) == 0, str(tf_sym(AP1, BP1, CP1)))
c.check("Ex1 controller realization gives (s+1)/s", sp.simplify(tf_sym(AC1, BC1, CC1, 1) - (s + 1) / s) == 0,
        str(tf_sym(AC1, BC1, CC1, 1)))
A1, B1, C1 = closed_loop(AP1, BP1, CP1, AC1, BC1, CC1, DC1)
c.check("Ex1 A_cl, B_cl, C_cl match claimed matrices (rebuilt from interconnection equations)",
        A1 == fm([[-2, 1], [-1, 0]]) and B1 == fm([[1], [1]]) and C1 == fm([[1, 0]]), f"A={A1}, B={B1}")
Wr1, Wo1 = ctrb(A1, B1), obsv(A1, C1)
c.check("Ex1 W_r equals claimed [[1,-1],[1,-1]] with rank 1", Wr1 == fm([[1, -1], [1, -1]]) and rank(Wr1) == 1,
        f"Wr={Wr1}, rank={rank(Wr1)}")
c.check("Ex1 W_o equals claimed [[1,0],[-2,1]] with rank 2", Wo1 == fm([[1, 0], [-2, 1]]) and rank(Wo1) == 2,
        f"Wo={Wo1}, rank={rank(Wo1)}")
cp1 = sp.Poly(sp.Matrix(A1).charpoly(s).as_expr(), s)
c.check("Ex1 det(sI-A_cl) = (s+1)^2", sp.expand(cp1.as_expr() - (s + 1) ** 2) == 0, str(sp.factor(cp1.as_expr())))
G1 = tf_sym(A1, B1, C1)
c.check("Ex1 G_yr = 1/(s+1) (degree 1 < 2), Hankel rank 1",
        sp.simplify(G1 - 1 / (s + 1)) == 0 and hankel_rank(A1, B1, C1) == 1, f"G={G1}, Hankel rank={hankel_rank(A1, B1, C1)}")

# ---------------------------------------------------------------- Example 2
AP2, BP2, CP2 = fm([[0, 1], [0, -2]]), fm([[0], [1]]), fm([[1, 1]])
AC2, BC2, CC2, DC2 = fm([[-1]]), fm([[1]]), fm([[1]]), F(0)
gP2 = tf_sym(AP2, BP2, CP2)
c.check("Ex2 plant realization gives (s+1)/(s(s+2))", sp.simplify(gP2 - (s + 1) / (s * (s + 2))) == 0, str(gP2))
c.check("Ex2 plant realization is minimal (ranks 2,2)",
        rank(ctrb(AP2, BP2)) == 2 and rank(obsv(AP2, CP2)) == 2, f"{rank(ctrb(AP2, BP2))},{rank(obsv(AP2, CP2))}")
c.check("Ex2 controller realization gives 1/(s+1)", sp.simplify(tf_sym(AC2, BC2, CC2) - 1 / (s + 1)) == 0, "")
A2, B2, C2 = closed_loop(AP2, BP2, CP2, AC2, BC2, CC2, DC2)
c.check("Ex2 A_cl, B_cl, C_cl match claimed matrices",
        A2 == fm([[0, 1, 0], [0, -2, 1], [-1, -1, -1]]) and B2 == fm([[0], [0], [1]]) and C2 == fm([[1, 1, 0]]),
        f"A={A2}")
Wr2, Wo2 = ctrb(A2, B2), obsv(A2, C2)
c.check("Ex2 W_r equals claimed, rank 3, det -1",
        Wr2 == fm([[0, 0, 1], [0, 1, -3], [1, -1, 0]]) and rank(Wr2) == 3 and sp.Matrix(Wr2).det() == -1,
        f"Wr={Wr2}, det={sp.Matrix(Wr2).det()}")
c.check("Ex2 W_o equals claimed, rank 2, row3 = -row1 - 2 row2",
        Wo2 == fm([[1, 1, 0], [0, -1, 1], [-1, 1, -2]]) and rank(Wo2) == 2
        and all(Wo2[2][j] == -Wo2[0][j] - 2 * Wo2[1][j] for j in range(3)), f"Wo={Wo2}")
cp2 = sp.Matrix(A2).charpoly(s).as_expr()
c.check("Ex2 det(sI-A_cl) = (s+1)^3", sp.expand(cp2 - (s + 1) ** 3) == 0, str(sp.factor(cp2)))
G2 = tf_sym(A2, B2, C2)
c.check("Ex2 G_yr = 1/(s+1)^2 (degree 2 < 3), Hankel rank 2",
        sp.simplify(G2 - 1 / (s + 1) ** 2) == 0 and hankel_rank(A2, B2, C2) == 2, f"G={sp.factor(G2)}")

# ---------------------------------------------------------------- Random instances
rng = np.random.default_rng(48)
pool = list(range(-4, 5))


def rand_instance(kind):
    """kind 'A': plant pole cancelled by controller zero; 'B': controller pole cancelled by plant zero;
    'N': no cancellation; 'AB': both."""
    while True:
        nP = int(rng.integers(1, 4))
        nC = int(rng.integers(1, 3))
        mP = int(rng.integers(0, nP))  # deg n_p < n_P (strictly proper)
        mC = int(rng.integers(0, nC + 1))
        dp = list(rng.choice(pool, nP))
        dc = list(rng.choice(pool, nC))
        npz = list(rng.choice(pool, mP))
        ncz = list(rng.choice(pool, mC))
        if kind in ("A", "AB"):
            if mC == 0:
                continue
            ncz[0] = dp[int(rng.integers(0, nP))]
        if kind in ("B", "AB"):
            if mP == 0:
                continue
            npz[0] = dc[int(rng.integers(0, nC))]
        # coprimeness of P and of C themselves; no pole shared between P and C (keeps series minimality clean)
        if set(npz) & set(dp) or set(ncz) & set(dc) or set(dp) & set(dc):
            continue
        nA = len([z for z in ncz if z in dp])  # zeros of C on plant poles
        nB = len([z for z in npz if z in dc])
        if kind == "A" and nB:
            continue
        if kind == "B" and nA:
            continue
        if kind == "N" and (nA or nB):
            continue
        kp = int(rng.choice([-3, -2, -1, 1, 2, 3]))
        kc = int(rng.choice([-3, -2, -1, 1, 2, 3]))
        return dp, dc, npz, ncz, kp, kc


stats = {}
for kind in ("A", "B", "N", "AB"):
    ok_nonmin = ok_pattern = ok_char = ok_deg = ok_eig = 0
    N = 60
    bad = []
    for _ in range(N):
        dp, dc, npz, ncz, kp, kc = rand_instance(kind)
        Dp, Dc = from_roots(dp), from_roots(dc)
        Np, Nc = from_roots(npz, kp), from_roots(ncz, kc)
        AP, BP, CP, DP = ccf(Np, Dp)
        AC, BC, CC, DC = ccf(Nc, Dc)
        assert DP == 0
        A, B, C = closed_loop(AP, BP, CP, AC, BC, CC, DC)
        n = len(A)
        rr, ro = rank(ctrb(A, B)), rank(obsv(A, C))
        hr = hankel_rank(A, B, C)
        # number of cancelled roots, with multiplicity of matched factors
        ncan = sum(min(npz.count(r) + ncz.count(r), dp.count(r) + dc.count(r)) for r in set(npz + ncz))
        # characteristic polynomial vs d_p d_c + n_p n_c
        cp = charpoly(A)
        target = padd(pmul(Dp, Dc), pmul(Np, Nc))
        ok_char += cp == target
        # McMillan degree = n - (#cancelled roots); claim requires < n whenever ncan>0
        ok_deg += hr == n - ncan
        minimal = rr == n and ro == n
        if kind == "N":
            ok_nonmin += minimal
        else:
            ok_nonmin += not minimal
        if kind == "A":
            ok_pattern += (rr < n) and (ro == n)
        elif kind == "B":
            ok_pattern += (rr == n) and (ro < n)
        elif kind == "AB":
            ok_pattern += (rr < n) and (ro < n)
        else:
            ok_pattern += minimal
        # cancelled root is still a closed-loop eigenvalue: char poly vanishes there
        cancelled = [r for r in set(npz + ncz) if r in dp + dc]
        val = all(sum(co * F(r) ** (len(cp) - 1 - i) for i, co in enumerate(cp)) == 0 for r in cancelled)
        ok_eig += val
        if not (cp == target and hr == n - ncan):
            bad.append((dp, dc, npz, ncz, kp, kc, rr, ro, hr))
    stats[kind] = (ok_nonmin, ok_pattern, ok_char, ok_deg, ok_eig, N, bad[:2])

for kind, label in (("A", "plant pole/controller zero"), ("B", "controller pole/plant zero"),
                    ("AB", "both kinds"), ("N", "no cancellation (control group)")):
    ok_nonmin, ok_pattern, ok_char, ok_deg, ok_eig, N, bad = stats[kind]
    c.check(f"random[{kind}] det(sI-A_cl) == d_p d_c + n_p n_c exactly ({label})", ok_char == N, f"{ok_char}/{N} {bad}")
    c.check(f"random[{kind}] Hankel (McMillan) degree == n - #cancelled roots", ok_deg == N, f"{ok_deg}/{N} {bad}")
    if kind == "N":
        c.check("random[N] without cancellation the closed loop IS minimal (checks can discriminate)",
                ok_nonmin == N, f"{ok_nonmin}/{N}")
    else:
        c.check(f"random[{kind}] closed-loop realization is NOT both reachable and observable", ok_nonmin == N,
                f"{ok_nonmin}/{N}")
        c.check(f"random[{kind}] cancelled root remains an eigenvalue of A_cl", ok_eig == N, f"{ok_eig}/{N}")
    exp = {"A": "unreachable only", "B": "unobservable only", "AB": "both fail", "N": "minimal"}[kind]
    c.check(f"random[{kind}] failure pattern = {exp} (claimed mechanism)", ok_pattern == N, f"{ok_pattern}/{N}")

# ---------------------------------------------------------------- special cases
# complex-conjugate cancellation: degree drops by 2
Dp = from_roots([-1])
Dp = pmul(Dp, [F(1), F(2), F(5)])  # (s+1)(s^2+2s+5)
Np = [F(1)]
Dc = from_roots([0, -3])
Nc = [F(1), F(2), F(5)]  # controller zeros -1 +- 2i
AP, BP, CP, _ = ccf(Np, Dp)
AC, BC, CC, DC = ccf(Nc, Dc)
A, B, C = closed_loop(AP, BP, CP, AC, BC, CC, DC)
hr = hankel_rank(A, B, C)
cp = sp.Poly([sp.Rational(x.numerator, x.denominator) for x in charpoly(A)], s).as_expr()
c.check("complex pair cancellation: McMillan degree drops by 2 (5 -> 3), s^2+2s+5 divides char poly",
        hr == 3 and sp.rem(cp, s**2 + 2 * s + 5, s) == 0 and rank(ctrb(A, B)) == 3 and rank(obsv(A, C)) == 5,
        f"Hankel={hr}, rr={rank(ctrb(A, B))}, ro={rank(obsv(A, C))}")

# unstable cancellation: hidden RHP closed-loop pole, G_yr stable
A, B, C = closed_loop(*ccf([F(1)], from_roots([1]))[:3], *ccf(from_roots([1]), from_roots([0])))
eigs = np.linalg.eigvals(np.array(A, dtype=float))
Gu = tf_sym(A, B, C)
c.check("unstable cancellation P=1/(s-1), C=(s-1)/s: A_cl has eigenvalue +1 but G_yr=1/(s+1)",
        np.min(np.abs(eigs - 1.0)) < 1e-9 and sp.simplify(Gu - 1 / (s + 1)) == 0, f"eig={eigs}, G={Gu}")

# limiting case: the "trivial" no-dynamics controller (n_C = 0, C = k) cannot cancel; minimal loop
AP, BP, CP, _ = ccf([F(1)], from_roots([-1, -2]))
A = [[AP[i][j] - 2 * BP[i][0] * CP[0][j] for j in range(2)] for i in range(2)]
c.check("static gain C=2, P=1/((s+1)(s+2)): no cancellation -> minimal (ranks 2,2)",
        rank(ctrb(A, BP)) == 2 and rank(obsv(A, CP)) == 2 and hankel_rank(A, [[2 * x[0]] for x in BP], CP) == 2,
        f"{rank(ctrb(A, BP))},{rank(obsv(A, CP))}")

# well-posedness / degree: char poly has exact degree n_P+n_C (leading coeff 1) in Ex1, Ex2
c.check("char poly degree equals n_P+n_C in both examples (deg n_p n_c < n_P+n_C)",
        sp.degree(cp1.as_expr(), s) == 2 and sp.degree(cp2, s) == 3, "")

c.finish()
