"""Checks of 30 frozen keys. Symbolic identities and explicit witnesses supplement
the recorded proofs. Finite dimensional/sample sweeps check examples only.
Run from the repo with .venv/Scripts/python q3/proof_bank/verify_dec03_b.py.
"""

from pathlib import Path
import hashlib
from itertools import product

import numpy as np
import sympy as sp

s, z, t = sp.symbols("s z t", real=True)
a, b, h, w, r = sp.symbols("a b h w r", positive=True)
M = sp.Matrix
R = sp.Rational


def zero(expr):
    assert sp.simplify(expr) == 0, expr


def case315():
    # Log derivative difference is the derivative of the quotient times G2/G1.
    f, g = (sp.Function(name)(s) for name in ("f", "g"))
    zero(sp.diff(f / g, s) * g / f - (f.diff(s) / f - g.diff(s) / g))


def case342():
    # Squared distance to the claimed maximizing unit row encodes the gap.
    d, e = sp.symbols("d e", real=True)
    norm = sp.sqrt(d * d + e * e)
    u = M([sp.cos(t), sp.sin(t)])
    v = M([d, e])
    zero(norm * (u - v / norm).dot(u - v / norm) / 2 - (norm - u.dot(v)))


def case343():
    for n in range(2, 7):
        N = sp.zeros(n)
        for j in range(n - 1):
            N[j, j + 1] = 1
        v = M(sp.symbols(f"v:{n}"))
        K = M.hstack(*(N**j * v for j in reversed(range(n))))
        assert K.is_upper and all(K[j, j] == v[-1] for j in range(n))
        # The shifted columns equal the unshifted columns times a unit triangular matrix.
        S = M(
            [
                [sp.binomial(j, i) * a ** (j - i) if j >= i else 0 for j in range(n)]
                for i in range(n)
            ]
        )
        assert M.hstack(*(N**j * v for j in range(n))) * S == M.hstack(
            *((a * sp.eye(n) + N) ** j * v for j in range(n))
        )


def case355():
    W = M([[5, 4], [4, 5]])  # SPD square root is [[2,1],[1,2]]
    root = W ** R(1, 2)
    S = root.inv()
    A = M([[-1, 0], [0, -2]])
    # Construct Gramian equations, check the transformed equations directly.
    O = M([[3, 1], [1, 2]])
    F = S * A * S.inv()
    Q = -(A * W + W * A.T)
    D = -(A.T * O + O * A)
    assert Q.is_positive_definite and D.is_positive_definite
    assert F + F.T + S * Q * S.T == sp.zeros(2)
    V = root * O * root
    assert F.T * V + V * F + S.inv().T * D * S.inv() == sp.zeros(2)


def case366():
    pulse = (sp.exp(-a * t) - sp.exp(-b * t)) / (b - a)
    zero(sp.integrate(pulse, (t, 0, sp.oo)) - 1 / (a * b))
    zero(sp.laplace_transform(pulse, t, s, noconds=True) - 1 / ((s + a) * (s + b)))


def case393():
    # Parametric boundary: minima are attained and residuals are squares.
    zero(1 + sp.cos(t) - 2 * sp.cos(t / 2) ** 2)
    zero(1 + sp.sin(t) - (sp.cos(t / 2) + sp.sin(t / 2)) ** 2)
    assert sp.cos(sp.pi) == sp.sin(-sp.pi / 2) == -1
    # Stable center, marginal damping endpoint.
    assert sp.solve(s * s + 1, s) == []  # s is real: no real roots
    assert (1j) ** 2 + 1 == 0


def case409():
    # For an arbitrary point u in the unit disk, each summand is admissible.
    u = sp.symbols("u", complex=True)
    zero((a * u + b * u) / (a + b) - u)
    zero(sp.Abs(a * u) - a * sp.Abs(u))
    zero(sp.Abs(b * u) - b * sp.Abs(u))


def case414():
    c = sp.symbols("c", real=True)
    var = a * t * t + b * (1 - t) ** 2 + 2 * c * t * (1 - t)
    optimum = sp.solve(var.diff(t), t)[0]
    denom = a + b - 2 * c  # positive: quadratic form at (1,-1)
    zero(var.diff(t, 2) - 2 * denom)
    zero(optimum * denom - (b - c))
    zero((optimum - 1) * denom - (c - a))
    zero(var - var.subs(t, optimum) - denom * (t - optimum) ** 2)


def case425():
    A = M([[-a, -w], [w, -a]])
    E = sp.exp(-a * t) * M([[sp.cos(w * t), -sp.sin(w * t)], [sp.sin(w * t), sp.cos(w * t)]])
    assert (E.diff(t) - A * E).applyfunc(sp.simplify) == sp.zeros(2)
    O = M.vstack(M([[1, 0]]), E[:1, :])
    assert (O.inv()[1, :] - M([[sp.cot(w * t), -sp.exp(a * t) / sp.sin(w * t)]])).applyfunc(
        sp.trigsimp
    ) == sp.zeros(1, 2)


def case442():
    x, u = sp.symbols("x u")
    y = sp.exp(-a * h) * x + sp.integrate(sp.exp(-a * t) * b * u, (t, 0, h))
    zero((y - sp.exp(-a * h) * x) / (b * (1 - sp.exp(-a * h)) / a) - u)
    zero(y.subs(x, b * u / a) - b * u / a)


def case445():
    x = sp.symbols("x")
    series = sp.series((1 - x) / (1 - r * x) / (1 - x), x, 0, 8).removeO()
    assert all(series.coeff(x, k) == r**k for k in range(8))
    assert series.subs(r, 0) == 1 and series.coeff(x, 1).subs(r, -R(1, 2)) < 0


def case456():
    # Cubic Hurwitz determinants and curvature of the strict boundary.
    H = M([[a, 1, 0], [1, b, 0], [0, a, 1]])
    assert [H[:i, :i].det() for i in (1, 2, 3)] == [a, a * b - 1, a * b - 1]
    assert sp.diff(1 / a, a, 2).is_positive


def case466():
    F = M([[-1, 4], [0, -1]])
    period = F.T.exp() * F.exp()
    eig = max(float(v) for v in period.eigenvals())
    assert set(F.eigenvals()) == {-1} and eig > 1


def case482():
    physical = s + a + b * sp.exp(-s * h)
    zero(physical.subs(s, a * z) / a - (z + 1 + b / a * sp.exp(-z * (a * h))))


def case486():
    num = (s + 2) * (a - s)
    # Resultant detects all cancellations including complex ones.
    res = sp.resultant(num, (s + 3) ** 2 * (s + a), s)
    assert sp.solve(res, a) == [2]
    for v, deg in [(2, 2), (3, 3), (4, 3)]:
        H = sp.cancel(num.subs(a, v) / ((s + 3) ** 2 * (s + v)))
        assert sp.degree(sp.denom(H), s) == deg


def case488():
    P = (s + 2) / (s + 1) ** 2
    sensor = 1 / (s + 2)
    n, d = sp.fraction(P)
    A, B = sp.fraction(sensor)
    assert sp.gcd(n, d) == sp.gcd(A, B) == 1
    assert sp.gcd(n * B, d * B + n * A) == s + 2
    zero(P / (1 + P * sensor) - (s + 2) / ((s + 1) ** 2 + 1))


def case512():
    A = M([[0, 1], [0, 0]])
    B = M([0, 1])
    P = M([[a * b, a], [a, b]])
    Q = sp.diag(a * a, b * b - 2 * a)
    assert A.T * P + P * A - P * B * B.T * P + Q == sp.zeros(2)
    zero(P.det() - a * (b * b - a))
    zero((s * sp.eye(2) - A + B * B.T * P).det() - (s * s + b * s + a))


def case529():
    B = M([1, 1])
    X = sp.diag(2, 1) * B * t + B * z
    v = sp.solve(sum(X) - 5, z)[0]
    zero(X[0] - X[1] - t)
    zero(4 * (t * t + v * v - 2) - (t - 1) * (13 * t - 17))
    assert all(v.subs(t, x) >= 0 for x in (1, R(17, 13)))


def case541():
    k, d = sp.symbols("k d", real=True)
    shifted = sp.Poly((s * s + (b + d) * s + k).subs(s, z - 2), z)
    linear, constant = shifted.all_coeffs()[1:]
    assert linear.diff(b) == 1 and constant.diff(b) == -2
    assert linear.subs(b, 1) == d - 3 and constant.subs(b, 3) == k - 2 * d - 2
    assert sp.solve(constant.subs({b: 3, k: 9}), d) == [R(7, 2)]


def case551():
    p, q = sp.symbols("p q")
    A = M([[1 - p, 1], [-q, 1]])
    poly = (z * sp.eye(2) - A).det()
    assert poly.subs(z, 1).expand() == q
    assert sp.solve(sp.Poly(poly - (z - R(1, 2)) ** 2, z).all_coeffs(), (p, q)) == {
        p: 1,
        q: R(1, 4),
    }
    # Minimum possible |1-r exp(i theta)| squared at fixed radius.
    zero((1 - r * sp.cos(t)) ** 2 + (r * sp.sin(t)) ** 2 - (1 - r) ** 2 - 2 * r * (1 - sp.cos(t)))


def case552():
    x = sp.integrate(sp.exp(t - 2), (t, b, b + 1))
    zero(x.subs(b, R(1, 2)) - sp.exp(-R(1, 2)) + sp.exp(-R(3, 2)))
    zero(x.diff(b) - sp.exp(b - 2) * (sp.E - 1))
    zero(sp.integrate(sp.exp(t - (b + 1)), (t, b, b + 1)) - (1 - sp.exp(-1)))


def case554():
    pre = sp.integrate(sp.exp(-a * t), (t, 0, h))
    model = {a: sp.log(4) / h, r: 4 * b * sp.log(4) / (3 * h)}
    zero((r * pre).subs(model) - b)
    zero((r * pre * sp.exp(-a * h)).subs(model) - b / 4)
    assert model[r].subs(b, 3 * h / (4 * sp.log(4))) == 1 and model[r].subs(b, 0) == 0


def case557():
    p = sp.Poly((s * s + t * s + 1) * (s * s + (4 - t) * s + 1), s)
    assert p.all_coeffs() == [1, 4, -t * t + 4 * t + 2, 4, 1]
    B = p.nth(2)
    assert [B.subs(t, i) for i in (0, 2)] == [2, 6]
    zero(B.diff(t) - 2 * (2 - t))
    zero((s * s + (4 - t) * s + 1).subs(s, -1) - (t - 2))


def case564():
    # Minimal polynomial of primitive sixth root and exact double-root divisibility.
    base = sp.cyclotomic_poly(6, s)
    coeffs = sp.symbols("c:5")
    P = sum(c * s**i for i, c in enumerate(coeffs))
    conditions = sp.Poly(sp.rem(P, base**2, s), s).all_coeffs() + [P.subs(s, 1) - 1]
    assert sp.linsolve(conditions, coeffs) == {(1, -2, 3, -2, 1)}


def case583():
    cost = a / r + b * r
    assert sp.solve(cost.diff(r), r) == [sp.sqrt(a) / sp.sqrt(b)]
    assert cost.diff(r, 2).is_positive
    zero(cost.subs(r, sp.sqrt(a / b)) - 2 * sp.sqrt(a * b))
    assert cost.subs(r, 1) == a + b
    B = sp.symbols("B")
    dc = sp.integrate(a * sp.exp(-t) - B * sp.exp(-2 * t) + b * sp.exp(-3 * t), (t, 0, sp.oo))
    assert sp.solve(dc - 1, B) == [2 * a + 2 * b / 3 - 2]


def case598():
    # Exact rational examples, including both half-integer ties and displaced bins.
    def step(x, ref):
        return x - sp.floor(x - ref + R(1, 2))

    for x, ref in product([R(k, 8) for k in range(-24, 25)], [R(k, 4) for k in range(-8, 9)]):
        first = step(x, 0)
        second = step(first, ref)
        assert step(second, 0) == first
        assert (first == second) == bool(ref - R(1, 2) <= first < ref + R(1, 2))


def case599():
    for n in (2, 3, 6, 20, 80):
        A = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1) - 2 * np.eye(n)
        eig = np.linalg.eigvalsh(A)
        predicted = 2 * np.cos(np.arange(1, n + 1) * np.pi / (n + 1)) - 2
        assert np.allclose(eig, predicted[::-1]) and eig[-1] < 0
    assert sp.limit(2 * sp.cos(sp.pi / (t + 1)) - 2, t, sp.oo) == 0


def case617():
    A = M([[-2 * a, 1], [-a * a, 0]])
    solution = (A * t).exp() * M([1, 0])
    zero(solution[1] + a * a * t * sp.exp(-a * t))
    peak = -solution[1]
    assert sp.solve(peak.diff(t), t) == [1 / a]
    zero(peak.subs(t, 1 / a) - a / sp.E)


def case628():
    P = (s - 1) / (s + 2)
    S = (s * s + t * s + z) / (s + 3) ** 2
    assert sp.solve(S.subs(s, 1) - 1, z) == [15 - t]
    C = sp.cancel(((1 - S) / (P * S)).subs(z, 15 - t))
    zero(C - (6 - t) * (s + 2) / (s * s + t * s + 15 - t))
    zero(1 / (1 + P * C) - S.subs(z, 15 - t))
    assert sp.solve((s * s + t * s + 15 - t).subs(s, -2), t) == [R(19, 3)]
    assert C.subs(t, 6) == 0


def case633():
    phase = -2 * sp.atan(w / a)
    zero(-phase.diff(w) - sp.sin(2 * sp.atan(w / a)) / w)
    # Eliminate second angle using total angle 3*pi/4.
    zero(sp.sin(2 * (3 * sp.pi / 4 - t)) + sp.cos(2 * t))
    half = 3 * sp.pi / 8
    zero(sp.sin(2 * half) + sp.cos(2 * half))
    zero(1 / sp.tan(half) - (sp.sqrt(2) - 1))


if __name__ == "__main__":
    bank = Path(__file__).resolve().parents[1] / "all_q3_questions.md"
    frozen = bank.read_text(encoding="utf8").encode()
    assert (
        hashlib.sha256(frozen).hexdigest()
        == "374bcc107deb1f217e123ba2dc924f7fe0b2477c5579b94502b9cc8b1db22f0b"
    ), "Frozen bank changed; recheck keys"
    for name, check in sorted(globals().copy().items()):
        if name.startswith("case"):
            check()
            print("Q3-" + name[4:] + ": PASS")
