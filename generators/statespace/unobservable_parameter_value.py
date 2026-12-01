"""Positive parameter value that makes a two-state output unobservable.

Conventions: config/conventions.md.

xdot = Ax with A = [[a11, a12], [a21, a22]], y = x1 + c x2. The pair (A, C) loses observability
exactly when det [C; CA] = -a21 c^2 + (a22 - a11) c + a12 = 0. Seeds keep a12/a21 > 0, so the two
real roots have opposite signs and exactly one is positive; that root is asked for.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Observability condition on a parameter",
    "family": "unobservable-output-parameter",
    "axis_a": "A7",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"$y=x_{1}+c\\,x_{2}$": "$y=x_{1}+c\\,x_{2}$"}


def _positive_root(a11, a12, a21, a22):
    import sympy as sp

    c = sp.Symbol("c")
    cm = sp.Matrix([[1, c]])
    am = sp.Matrix([[a11, a12], [a21, a22]])
    det = sp.expand(sp.Matrix.vstack(cm, cm * am).det())
    roots = [r for r in sp.solve(det, c) if r.is_real and r > 0]
    return roots


def _signed(x, var, first=False):
    if x == 0:
        return ""
    mag = "" if abs(x) == 1 else str(abs(x))
    sign = "-" if x < 0 else ("" if first else "+")
    return f"{sign}{mag}{var}"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a11, a22 = rng.randint(-4, 3), rng.randint(-4, 3)
        a21 = rng.choice([1, 2, 3, -1, -2, -3])
        a12 = rng.choice([1, 2, 3, 4, 5]) * (1 if a21 > 0 else -1)
        roots = _positive_root(a11, a12, a21, a22)
        if len(roots) == 1 and not roots[0].is_integer:
            break
    row1 = _signed(a11, "x_{1}", True) + _signed(a12, "x_{2}", a11 == 0)
    row2 = _signed(a21, "x_{1}", True) + _signed(a22, "x_{2}")
    prompt = (
        "An autonomous two-state system obeys "
        f"$\\dot x_{{1}}={row1}$ and $\\dot x_{{2}}={row2}$, and it is measured through the "
        "single output $y=x_{1}+c\\,x_{2}$, where $c$ is a real constant. Find the positive value "
        "of $c$ for which the system is not observable from $y$. Give $c$ exactly."
    )
    return prompt, (a11, a12, a21, a22)


def solve_symbolic(params):
    roots = _positive_root(*params)
    assert len(roots) == 1
    return roots[0]


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a11, a12, a21, a22 = params
    am = np.array([[a11, a12], [a21, a22]], dtype=float)
    # Independent route (PBH): the output is blind to an eigenvector v exactly when C v = 0,
    # i.e. c = -v1/v2 for a real eigenvector.
    vals, vecs = np.linalg.eig(am)
    cands = []
    for k in range(2):
        v = vecs[:, k]
        if abs(vals[k].imag) < 1e-12 and abs(v[1]) > 1e-12:
            cands.append(float((-v[0] / v[1]).real))
    positive = [c for c in cands if c > 0]
    assert len(positive) == 1
    c = positive[0]
    cm = np.array([[1.0, c]])
    assert numbers_match(float(np.linalg.det(np.vstack([cm, cm @ am]))), 0.0, rtol=0, atol=1e-9)
    return c
