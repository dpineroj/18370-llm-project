"""Decide controllability of a three-state single-input pair.

Conventions: config/conventions.md.

Continuous time xdot = Ax + Bu. The pair is controllable exactly when the controllability matrix
[B, AB, A^2 B] has rank 3. Seeds produce both outcomes; uncontrollable pairs hide a decoupled
mode that B cannot reach but that is not visible from a zero entry of B alone.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Controllability test",
    "family": "controllability-decision-three-state",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"$\\dot x=Ax+Bu$": "$\\dot x=Ax+Bu$"}


def _term(coef, var, first):
    if coef == 0:
        return ""
    mag = "" if abs(coef) == 1 else str(abs(coef))
    sign = "-" if coef < 0 else ("" if first else "+")
    return f"{sign}{mag}{var}"


def _row(coefs, b):
    parts = []
    for c, v in zip(coefs, ("x_{1}", "x_{2}", "x_{3}"), strict=True):
        piece = _term(c, v, not parts)
        if piece:
            parts.append(piece)
    piece = _term(b, "u", not parts)
    if piece:
        parts.append(piece)
    return "".join(parts) or "0"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    want = seed % 2 == 0
    while True:
        if want:
            a = [[rng.randint(-3, 3) for _ in range(3)] for _ in range(3)]
            b = [rng.randint(-2, 2) for _ in range(3)]
        else:
            a, b = _hidden_uncontrollable(rng)
        if sum(1 for x in b if x) < 2 or sum(1 for r in a for x in r if x) < 5:
            continue
        if max(abs(x) for r in a for x in r) > 9 or max(abs(x) for x in b) > 9:
            continue
        import sympy as sp

        if len(set(sp.Matrix(a).eigenvals(multiple=True))) < 3:
            continue  # distinct eigenvalues keep the numeric PBH test well conditioned
        if _controllable(a, b) == want:
            break
    eqs = ",\\quad ".join(f"\\dot x_{{{i + 1}}}={_row(a[i], b[i])}" for i in range(3))
    prompt = (
        "A three-state system with scalar input $u$ obeys\n"
        "$$\n"
        f"{eqs}\n"
        "$$\n"
        "Writing it as $\\dot x=Ax+Bu$ with $x=(x_{1},x_{2},x_{3})$, is the pair $(A,B)$ "
        "controllable? Answer true or false."
    )
    return prompt, (tuple(map(tuple, a)), tuple(b))


def _hidden_uncontrollable(rng):
    """Kalman form [[Ac, A12], [0, Au]], [bc; 0] under an integer unimodular T (det = 1)."""
    import sympy as sp

    abar = sp.Matrix([[rng.randint(-2, 2), rng.randint(-2, 2), rng.randint(-2, 2)],
                      [rng.choice([1, -1, 2]), rng.randint(-2, 2), rng.randint(-2, 2)],
                      [0, 0, rng.randint(-3, 3)]])
    bbar = sp.Matrix([rng.choice([1, -1, 2]), 0, 0])
    t = sp.eye(3)
    for _ in range(2):
        i, j = rng.sample(range(3), 2)
        e = sp.eye(3)
        e[i, j] = rng.choice([1, -1])
        t = t * e
    a = t * abar * t.inv()
    b = t * bbar
    return [[int(a[i, j]) for j in range(3)] for i in range(3)], [int(x) for x in b]


def _controllable(a, b):
    import sympy as sp

    am, bm = sp.Matrix(a), sp.Matrix(b)
    return sp.Matrix.hstack(bm, am * bm, am * am * bm).rank() == 3


def solve_symbolic(params):
    return _controllable(*params)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, b = np.array(params[0], dtype=float), np.array(params[1], dtype=float)
    # Independent route: PBH test, rank [lambda I - A, B] at every eigenvalue of A.
    full = True
    for lam in np.linalg.eigvals(a):
        mat = np.hstack([lam * np.eye(3) - a, b.reshape(3, 1)])
        sv = np.linalg.svd(mat, compute_uv=False)
        if numbers_match(float(sv[-1]), 0.0, rtol=0, atol=1e-7 * float(sv[0])):
            full = False
    return bool(full)
