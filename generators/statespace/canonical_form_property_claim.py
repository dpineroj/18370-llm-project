"""True/false: what does controllable canonical form guarantee?

Conventions: config/conventions.md.

A controllable-canonical realization is always controllable (true) but need not be observable:
for G = (s+1)/((s+1)(s+2)) written without cancelling, the realization is unobservable (false).
"""

META = {
    "target_section": "q2",
    "topic": "Canonical realizations",
    "family": "controllable-canonical-property-claim",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"controllable canonical form": "controllable canonical form"}

CLAIMS = (("observable", "observable"), ("controllable", "controllable"))


def render(seed):
    assert isinstance(seed, int)
    key, prop = CLAIMS[seed % 2]
    prompt = (
        "Claim: every single-input single-output state-space model written in controllable "
        f"canonical form (companion-form $A$, input matrix $B=(0,\\dots,0,1)^{{T}}$) is {prop}. "
        "Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    a0, a1, a2 = sp.symbols("a0 a1 a2")
    a = sp.Matrix([[0, 1, 0], [0, 0, 1], [-a0, -a1, -a2]])
    b = sp.Matrix([0, 0, 1])
    ctrb = b.row_join(a * b).row_join(a * a * b)
    if key == "controllable":
        return bool(sp.simplify(ctrb.det()) != 0 and ctrb.det().is_constant())
    # Counterexample: denominator (s+1)(s+2), numerator s+1 -> C = [1, 1].
    a2x = sp.Matrix([[0, 1], [-2, -3]])
    c = sp.Matrix([[1, 1]])
    return c.col_join(c * a2x).rank() == 2


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    rng = np.random.default_rng(2)
    for _ in range(20):
        coeffs = rng.normal(size=3)
        a = np.vstack([np.eye(3)[1:], -coeffs[::-1]])
        b = np.array([[0.0], [0.0], [1.0]])
        ctrb = np.hstack([b, a @ b, a @ a @ b])
        assert numbers_match(abs(np.linalg.det(ctrb)), 1.0, rtol=1e-9, atol=0)
    if key == "controllable":
        return True
    a2x = np.array([[0.0, 1.0], [-2.0, -3.0]])
    c = np.array([[1.0, 1.0]])
    return bool(np.linalg.matrix_rank(np.vstack([c, c @ a2x])) == 2)
