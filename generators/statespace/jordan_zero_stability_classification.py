"""Lyapunov stability class of xdot = A x for 2x2 A with eigenvalues on the imaginary axis.

Conventions: config/conventions.md.

Asymptotically stable iff all eigenvalues have negative real part. Stable but not asymptotically
iff none has positive real part and every imaginary-axis eigenvalue is semisimple (no Jordan
block). A Jordan block at 0 ([[0,1],[0,0]]) gives t-growth: unstable.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Lyapunov stability of linear systems",
    "family": "linear-lyapunov-stability-class",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D2",
    "choices": ("asymptotically stable", "stable but not asymptotically stable", "unstable"),
}
CONVENTIONS = {"Lyapunov sense": "Lyapunov sense"}

CASES = (
    ((0, 1), (0, 0)),
    ((0, 0), (0, 0)),
    ((0, 1), (-4, 0)),
    ((0, 1), (0, -2)),
    ((-1, 1), (0, -1)),
    ((0, 1), (0, 3)),
    ((0, 2), (0, 0)),
    ((0, -1), (1, 0)),
)


def _rhs(row, i):
    terms = []
    for c, var in zip(row, ("x_{1}", "x_{2}"), strict=True):
        if c == 0:
            continue
        mag = "" if abs(c) == 1 else str(abs(c))
        terms.append(("-" if c < 0 else ("+" if terms else "")) + mag + var)
    return f"\\dot x_{{{i}}}=" + ("".join(terms) or "0")


def render(seed):
    assert isinstance(seed, int)
    a = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        f"Classify the equilibrium $x=0$ of ${_rhs(a[0], 1)}$, ${_rhs(a[1], 2)}$ in the "
        "Lyapunov sense. Answer with exactly one of: asymptotically stable, stable but not "
        "asymptotically stable, unstable."
    )
    return prompt, a


def solve_symbolic(a):
    import sympy as sp

    m = sp.Matrix(a)
    ev = m.eigenvals()
    if all(sp.re(e) < 0 for e in ev):
        return "asymptotically stable"
    if any(sp.re(e) > 0 for e in ev):
        return "unstable"
    for e, alg in ev.items():
        if sp.re(e) == 0 and len((m - e * sp.eye(2)).nullspace()) < alg:
            return "unstable"
    return "stable but not asymptotically stable"


def solve_numeric(a):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    m = np.array(a, float)
    norms = [np.linalg.norm(expm(m * t), 2) for t in (50.0, 100.0, 200.0)]
    assert numbers_match(float(all(np.isfinite(norms))), 1.0, rtol=0, atol=0)
    if norms[-1] < 1e-8:
        return "asymptotically stable"
    if norms[-1] > 1.5 * norms[0]:
        return "unstable"
    return "stable but not asymptotically stable"
