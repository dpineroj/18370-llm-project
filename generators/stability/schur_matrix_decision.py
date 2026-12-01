"""Decide asymptotic stability of a 2x2 discrete-time state equation (spectral radius < 1).

Conventions: config/conventions.md.

x[k+1] = A x[k] is asymptotically stable iff both eigenvalues satisfy |z| < 1, which for 2x2 A is
|det A| < 1 and |tr A| < 1 + det A. Seeds include det A = 1 with complex eigenvalues on the unit
circle (not asymptotically stable) next to strictly stable and unstable matrices.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Discrete-time state-space stability",
    "family": "discrete-state-matrix-schur-decision",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"asymptotically stable": "asymptotically stable"}

VALUES = [Fraction(v) for v in ("-1", "-0.5", "0", "0.5", "1", "1.5", "0.25", "-0.25")]


def _fmt(v):
    return format(float(v), "g")


def _rho_class(a):
    (p, q), (r, s) = a
    tr, det = p + s, p * s - q * r
    disc = tr * tr - 4 * det
    if disc < 0:
        return "on" if det == 1 else ("in" if det < 1 else "out")
    return None


def _real_margin(tr, det):
    """Distance of the larger real eigenvalue modulus from 1."""
    root = float(tr * tr - 4 * det) ** 0.5
    rho = max(abs(float(tr) + root), abs(float(tr) - root)) / 2
    return abs(rho - 1)


def _term(c, var, first):
    if c == 0:
        return ""
    mag = "" if abs(c) == 1 else _fmt(abs(c))
    sign = "-" if c < 0 else ("" if first else "+")
    return f"{sign}{mag}{var}"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    want = ("on", "in", "out", "real")[seed % 4]
    while True:
        a = [[rng.choice(VALUES) for _ in range(2)] for _ in range(2)]
        tr, det = a[0][0] + a[1][1], a[0][0] * a[1][1] - a[0][1] * a[1][0]
        if det == 0 or a[0][1] == 0 or a[1][0] == 0:
            continue
        cls = _rho_class(a)
        if want == "real" and cls is None and _real_margin(tr, det) >= 0.05:
            break
        if want != "real" and cls == want and abs(abs(det) - 1) >= Fraction(1, 4) * (want != "on"):
            break
    rows = []
    for i in (0, 1):
        t1 = _term(a[i][0], "x_{1}[k]", True)
        t2 = _term(a[i][1], "x_{2}[k]", t1 == "")
        rows.append(f"$x_{{{i + 1}}}[k+1]={t1}{t2}$")
    prompt = (
        f"Is the origin of the discrete-time system {rows[0]}, {rows[1]} asymptotically stable? "
        "Answer true or false."
    )
    return prompt, tuple(tuple(str(v) for v in row) for row in a)


def solve_symbolic(a):
    import sympy as sp

    m = sp.Matrix([[sp.Rational(v) for v in row] for row in a])
    return all(sp.Abs(e) < 1 for e in m.eigenvals())


def solve_numeric(a):
    import numpy as np

    from verify._lib.answer import numbers_match

    m = np.array([[float(Fraction(v)) for v in row] for row in a])
    x = np.array([1.0, 0.7])
    for _ in range(4000):
        x = m @ x
    rho = max(abs(np.linalg.eigvals(m)))
    assert numbers_match(float(np.linalg.norm(x) < 1e-12), float(rho < 1 - 1e-9), rtol=0,
                         atol=0)
    return bool(np.linalg.norm(x) < 1e-12)
