"""True/false claims about what a state similarity transformation changes.

Conventions: config/conventions.md.

z = T x gives (T A T^{-1}, T B, C T^{-1}, D). Eigenvalues and the transfer function are
invariant (claims that they change: false); the B matrix generally changes (claim: true).
"""

META = {
    "target_section": "q2",
    "topic": "Similarity transformations",
    "family": "similarity-transformation-invariance-claims",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {"$z=Tx$": "$z=Tx$"}

CLAIMS = (
    ("eig", "the eigenvalues of the state matrix change"),
    ("tf", "the transfer function from $u$ to $y$ changes"),
    ("b", "the input matrix generally changes (it becomes $TB$)"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % len(CLAIMS)]
    prompt = (
        "A state-space model $\\dot x=Ax+Bu$, $y=Cx+Du$ is rewritten in new coordinates $z=Tx$ "
        f"with an invertible matrix $T$. Claim: under this change of coordinates, {text}. Is the "
        "claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s = sp.Symbol("s")
    a = sp.Matrix([[0, 1], [-2, -3]])
    b, c = sp.Matrix([0, 1]), sp.Matrix([[1, 0]])
    t = sp.Matrix([[1, 1], [0, 2]])
    at, bt, ct_ = t * a * t.inv(), t * b, c * t.inv()
    if key == "eig":
        return a.eigenvals() != at.eigenvals()
    if key == "tf":
        g = (c * (s * sp.eye(2) - a).inv() * b)[0]
        gt = (ct_ * (s * sp.eye(2) - at).inv() * bt)[0]
        return sp.simplify(g - gt) != 0
    return bt != b


def solve_numeric(key):
    import numpy as np

    from verify._lib.statespace import assert_similarity_invariant

    rng = np.random.default_rng(11)
    a, b = rng.normal(size=(3, 3)), rng.normal(size=(3, 1))
    c, d = rng.normal(size=(1, 3)), np.zeros((1, 1))
    t = rng.normal(size=(3, 3)) + 3 * np.eye(3)
    try:
        assert_similarity_invariant(a, b, c, d, t)
        invariant = True
    except AssertionError:
        invariant = False
    if key in ("eig", "tf"):
        return not invariant
    return bool(np.max(np.abs(t @ b - b)) > 1e-9)
