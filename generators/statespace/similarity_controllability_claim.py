"""Is controllability preserved by a change of state coordinates x = T z? True/false claims.

Conventions: config/conventions.md.

(A, B) -> (T^{-1} A T, T^{-1} B) gives ctrb' = T^{-1} ctrb, so the rank (controllability) is
preserved, along with the characteristic polynomial; B itself generally changes.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Controllability under coordinate change",
    "family": "similarity-controllability-claim",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"similarity transformation": "similarity transformation"}

CLAIMS = {
    0: "the two realizations have the same transfer function and the same eigenvalues, but "
       "one of them can be controllable while the other is not",
    1: "the two realizations have the same transfer function, the same eigenvalues, and are "
       "either both controllable or both uncontrollable",
    2: "the two realizations have the same characteristic polynomial and the same input "
       "matrix $B$",
}


def render(seed):
    assert isinstance(seed, int)
    kind = Random(seed).randrange(3)
    prompt = (
        "Two state-space realizations of the same single-input, single-output system are "
        "related by the similarity transformation $x=Tz$ with $T$ invertible. Claim: "
        f"{CLAIMS[kind]}. Is the claim true or false?"
    )
    return prompt, kind


def solve_symbolic(kind):
    import sympy as sp

    a = sp.Matrix(2, 2, sp.symbols("a11 a12 a21 a22"))
    b = sp.Matrix(sp.symbols("b1 b2"))
    t = sp.Matrix(2, 2, sp.symbols("t11 t12 t21 t22"))
    ti = t.inv()
    a2, b2 = ti * a * t, ti * b
    ctrb1 = sp.Matrix.hstack(b, a * b)
    ctrb2 = sp.Matrix.hstack(b2, a2 * b2)
    # ctrb2 = T^{-1} ctrb1 identically, so the ranks always agree.
    same_ctrb = sp.simplify(ctrb2 - ti * ctrb1) == sp.zeros(2, 2)
    s = sp.Symbol("s")
    same_poly = sp.simplify((s * sp.eye(2) - a2).det() - (s * sp.eye(2) - a).det()) == 0
    same_b = sp.simplify(b2 - b) == sp.zeros(2, 1)
    return {0: bool(not same_ctrb), 1: bool(same_ctrb and same_poly),
            2: bool(same_poly and same_b)}[kind]


def solve_numeric(kind):
    import numpy as np

    from verify._lib.answer import numbers_match

    rng = np.random.default_rng(3)
    rank_differs = False
    b_same_always = True
    for trial in range(200):
        a = rng.normal(size=(2, 2))
        b = rng.normal(size=(2, 1))
        if trial % 2:  # uncontrollable pair: b along an eigenvector of a symmetric a
            a = a + a.T
            b = np.linalg.eigh(a)[1][:, :1]
        t = rng.normal(size=(2, 2)) + 2 * np.eye(2)
        ti = np.linalg.inv(t)
        a2, b2 = ti @ a @ t, ti @ b
        r1 = np.linalg.matrix_rank(np.hstack([b, a @ b]), tol=1e-8)
        r2 = np.linalg.matrix_rank(np.hstack([b2, a2 @ b2]), tol=1e-8)
        rank_differs |= bool(r1 != r2)
        ev1 = np.sort_complex(np.linalg.eigvals(a))
        ev2 = np.sort_complex(np.linalg.eigvals(a2))
        assert all(numbers_match(abs(x - y), 0.0, rtol=0, atol=1e-8)
                   for x, y in zip(ev1, ev2, strict=True))
        b_same_always &= bool(np.allclose(b, b2))
    return {0: bool(rank_differs), 1: bool(not rank_differs), 2: bool(b_same_always)}[kind]
