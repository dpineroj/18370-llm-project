"""Decide asymptotic stability of xdot = Ax for an integer 3x3 matrix.

Conventions: config/conventions.md.

Stable iff every eigenvalue of A has negative real part; exact test by Routh-Hurwitz on the
characteristic polynomial. Seeds give both outcomes and reject eigenvalues within 0.05 of the
imaginary axis.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Stability of a linear state equation",
    "family": "state-matrix-hurwitz-decision",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"asymptotically stable": "asymptotically stable"}


def _row(coefs):
    parts = []
    for c, v in zip(coefs, ("x_{1}", "x_{2}", "x_{3}"), strict=True):
        if c == 0:
            continue
        mag = "" if abs(c) == 1 else str(abs(c))
        parts.append(("-" if c < 0 else ("+" if parts else "")) + mag + v)
    return "".join(parts) or "0"


def render(seed):
    import numpy as np

    assert isinstance(seed, int)
    rng = Random(seed)
    want = seed % 2 == 0
    while True:
        a = [[rng.randint(-4, 3) for _ in range(3)] for _ in range(3)]
        ev = np.linalg.eigvals(np.array(a, dtype=float))
        if np.min(np.abs(ev.real)) < 0.05 or bool(np.all(ev.real < 0)) != want:
            continue
        if sum(1 for r in a for x in r if x) < 6:
            continue
        break
    eqs = ",\\quad ".join(f"\\dot x_{{{i + 1}}}={_row(a[i])}" for i in range(3))
    prompt = (
        "Consider the linear system\n"
        "$$\n"
        f"{eqs}\n"
        "$$\n"
        "Is the equilibrium at the origin asymptotically stable? Answer true or false."
    )
    return prompt, tuple(map(tuple, a))


def solve_symbolic(a):
    import sympy as sp

    s = sp.Symbol("s")
    c = sp.Poly(sp.Matrix(a).charpoly(s).as_expr(), s).all_coeffs()
    a1, a2, a3 = c[1], c[2], c[3]
    return bool(a1 > 0 and a2 > 0 and a3 > 0 and a1 * a2 > a3)


def solve_numeric(a):
    import numpy as np

    from verify._lib.answer import numbers_match

    ev = np.linalg.eigvals(np.array(a, dtype=float))
    assert not numbers_match(float(np.min(np.abs(ev.real))), 0.0, rtol=0, atol=1e-3)
    return bool(np.all(ev.real < 0))
