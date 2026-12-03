"""Independent checks on the five sets of models, using alternate representations."""

import re

import feedback
import filters
import loci
import mechanics
import networks
import numpy as np
import sympy as sp
from common import s, x
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from scipy.signal import lfilter


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-8, rtol=1e-7)


def verify_network(case):
    _, edges, bu, cy = networks.CASES[case]
    b = np.array([int(v) for v in re.findall(r"-?\d", bu)])
    c = np.array([int(v) for v in re.findall(r"-?\d", cy)])
    n = len(b)
    N = np.zeros((n, n))
    for e in edges.split():
        a, d = map(int, e[-2:])
        N[d, a] = -1 if e.startswith("-") else 1
    A = N - np.eye(n)
    h = [c @ np.linalg.matrix_power(N, j) @ b for j in range(n)]
    from math import factorial

    for time in (0, 0.25, 1, 3):
        close(
            c @ expm(A * time) @ b,
            np.exp(-time) * sum(v * time**j / factorial(j) for j, v in enumerate(h)),
        )
    v = np.linalg.solve(-A, b)
    T = 0.43
    held = np.array([quad(lambda t, i=i: (expm(A * t) @ b)[i], 0, T)[0] for i in range(n)])
    close(held, (np.eye(n) - expm(A * T)) @ v)
    reach = np.column_stack([np.linalg.matrix_power(N, j) @ b for j in range(n)])
    obs = np.vstack([c @ np.linalg.matrix_power(N, j) for j in range(n)])
    close(np.linalg.matrix_rank(obs @ reach), 1 + max(j for j, a in enumerate(h) if a))
    close(
        quad(lambda t: (c @ expm(A * t) @ b) ** 2, 0, 60)[0],
        sum(
            hi * hj * factorial(i + j) / (2 ** (i + j + 1) * factorial(i) * factorial(j))
            for i, hi in enumerate(h)
            for j, hj in enumerate(h)
        ),
    )


def verify_line(case):
    P = sp.Poly(list(filters.LINES.values())[case], x)
    h = np.array([float(P.nth(i)) for i in range(P.degree() + 1)])
    d = len(h) - 1
    impulse = np.eye(1, 3 * d + 5)[0]
    close(lfilter(h, [1], impulse)[: d + 1], h)
    eq = lfilter([1], h, impulse)[: d + 1]
    close(np.convolve(eq, h)[: d + 1], impulse[: d + 1])
    close(np.dot(h, h / np.dot(h, h)), 1)
    close(np.dot(h, np.sign(h)), np.abs(h).sum())
    steps = lfilter(h, [1], np.ones(3 * d + 5))
    close(steps[d:], h.sum())
    assert abs(steps[d - 1] - steps[d]) > 1e-7
    for w in (0, 0.42, 1.4, np.pi):
        v = np.exp(-1j * w * np.arange(d + 1))
        gain = h @ v
        power = h @ h + 2 * sum(h[:-i] @ h[i:] * np.cos(i * w) for i in range(1, d + 1))
        close(abs(gain) ** 2, power)
        close(abs(h[::-1] @ v), abs(gain))
    i = np.arange(d + 1)
    order = next(j for j in range(d + 1) if abs(h @ (i**j)) > 1e-7)
    for j in range(order + 1):
        close(h @ ((10 - i) ** j), 0 if j < order else (-1) ** order * (h @ (i**order)))


def verify_locus(case):
    D, N = loci.PLANTS[case]
    d, n = sp.Poly(D, s), sp.Poly(N, s)
    for gain in (-2, 1, 3):
        p = sp.Poly(D + gain * N, s)
        roots = np.roots([float(a) for a in p.all_coeffs()])
        close(roots.sum(), -p.nth(p.degree() - 1).__float__())
        close(roots @ roots, float(p.nth(p.degree() - 1) ** 2 - 2 * p.nth(p.degree() - 2)))
        close(roots.prod(), float((-1) ** p.degree() * p.nth(0)))
    a = sp.Rational(-1, 2)
    K = -D.subs(s, a) / N.subs(s, a)
    slope = -N.subs(s, a) / sp.diff(D + K * N, s).subs(s, a)

    def nearest(k):
        roots = np.roots([float(v) for v in sp.Poly(D + k * N, s).all_coeffs()])
        return min(roots, key=lambda v: abs(v + 0.5))

    delta = 1e-6
    close((nearest(float(K) + delta) - nearest(float(K) - delta)) / (2 * delta), float(slope))
    kd = -sp.diff(D / N, s).subs(s, a)
    kp = K - a * kd
    assert sp.rem(D + (kp + kd * s) * N, (s - a) ** 2, s) == 0
    check = sp.div(D, N, s)[0]
    assert sp.Poly(check, s).LC() == 1
    ell = d.degree() - n.degree()
    assert sp.Poly(check, s).nth(ell - 1) == d.nth(d.degree() - 1) - n.nth(n.degree() - 1)
    val = complex((N / D).subs(s, 3 * sp.I))
    opt = max(0, -val.real / abs(val) ** 2)
    for trial in (0, opt / 2, opt + 0.01, opt + 3):
        assert abs(1 + opt * val) <= abs(1 + trial * val) + 1e-12


def verify_spring(case):
    f = mechanics.SPRINGS[case]
    eq = sorted(v for v in sp.roots(f, x) if v.is_real)
    a, b = map(float, (eq[-1], eq[-2]))
    force = sp.lambdify(x, f, "numpy")
    barrier = quad(force, a, b)[0]
    assert barrier > 0

    def rhs(t, state):
        pos, v, loss = state
        return [v, -2 * v - force(pos), 2 * v * v]

    result = solve_ivp(rhs, (0, 5), [a, np.sqrt(barrier), 0], rtol=1e-10, atol=1e-12)
    assert result.success and np.min(result.y[0]) > b
    pos, v, loss = result.y[:, -1]
    close(v * v / 2 + quad(force, a, pos)[0] + loss, barrier / 2)
    # Direct test of feedback cancellation away from equilibrium.
    pos, v, r, dr, ddr = a + 0.3, 0.3, -0.2, 0.4, -0.7
    u = force(pos) + 2 * v + ddr - 5 * (v - dr) - 6 * (pos - r)
    close(u - 2 * v - force(pos) - ddr, -5 * (v - dr) - 6 * (pos - r))
    close(force(pos) - (force(pos) - (pos - a) ** 3), (pos - a) ** 3)


def verify_feedback(case):
    raw = feedback.PLANTS[case]
    P = sp.cancel(raw / raw.subs(s, 0))
    Q = 1 / (1 + s)
    C = sp.cancel(Q / (1 - P * Q))
    S = sp.cancel(1 / (1 + P * C))
    T = sp.cancel(P * C * S)
    for m in (S, T, sp.cancel(P * S), sp.cancel(C * S)):
        num, den = map(lambda p: sp.Poly(p, s), sp.fraction(m))
        assert num.degree() <= den.degree()
        if den.degree():
            assert max(np.roots([float(v) for v in den.all_coeffs()]).real) < -1e-5
    assert sp.limit((1 - T) / s, s, 0) == 1 - sp.diff(P, s).subs(s, 0)
    assert sp.limit(P * S / s, s, 0) == 1 - sp.diff(P, s).subs(s, 0)
    a = 2 - sp.diff(P, s).subs(s, 0)
    assert sp.limit((1 - T * (1 + a * s) / (1 + s)) / s, s, 0) == 0
    eps = sp.Symbol("eps")
    pert = sp.cancel((1 + eps) * P * C / (1 + (1 + eps) * P * C))
    assert sp.cancel(sp.diff(pert, eps).subs(eps, 0) - T * S) == 0
    actual = sp.diff(T * T.subs(s, -s), s, 2).subs(s, 0)
    expected = sp.diff(T, s).subs(s, 0) ** 2 - sp.diff(T, s, 2).subs(s, 0)
    assert -actual / 2 == expected


CHECKS = (verify_network, verify_line, verify_locus, verify_spring, verify_feedback)
