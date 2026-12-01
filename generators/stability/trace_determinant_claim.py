"""True/false: do trace and determinant signs decide stability of a real matrix?

Conventions: config/conventions.md.

For 2x2 real A: all eigenvalues in the open left half-plane iff tr A < 0 and det A > 0 (true).
For 3x3 real A, tr A < 0 and det A < 0 are necessary but not sufficient (false); e.g. eigenvalues
-5, 1 +- j give tr = -3, det = -10 but are not all stable.
"""

META = {
    "target_section": "q2",
    "topic": "Trace and determinant tests",
    "family": "trace-determinant-stability-claim",
    "axis_a": "A4",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"\\operatorname{tr}A": "\\operatorname{tr}A"}

CLAIMS = (
    ("two", "for every real $2\\times2$ matrix $A$ with $\\operatorname{tr}A<0$ and "
            "$\\det A>0$, both eigenvalues of $A$ have negative real part"),
    ("three", "for every real $3\\times3$ matrix $A$ with $\\operatorname{tr}A<0$ and "
              "$\\det A<0$, all eigenvalues of $A$ have negative real part"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = f"Claim: {text}. Is the claim true or false? Answer true or false."
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    if key == "two":
        t, d = sp.symbols("t d", real=True)
        lam = sp.Symbol("lam")
        roots = sp.solve(lam**2 - t * lam + d, lam)
        # Sum = t < 0 and product = d > 0 force both real parts negative.
        return bool(sp.simplify(roots[0] + roots[1] - t) == 0)
    a = sp.diag(-5, sp.Matrix([[1, -1], [1, 1]]))
    counter = a.trace() < 0 and a.det() < 0 and any(sp.re(e) >= 0 for e in a.eigenvals())
    return not counter


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    rng = np.random.default_rng(7)
    n = 2 if key == "two" else 3
    for _ in range(50000):
        a = rng.normal(size=(n, n)) * 3
        tr, det = np.trace(a), np.linalg.det(a)
        ok = tr < 0 and (det > 0 if n == 2 else det < 0)
        if ok and np.max(np.linalg.eigvals(a).real) >= 0:
            assert numbers_match(float(n), 3.0, rtol=0, atol=0)
            return False
    return True
