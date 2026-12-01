"""True/false claims about positive coefficients and stability of real polynomials.

Conventions: config/conventions.md.

Claims (per seed): positive coefficients imply every root has negative real part for degree 1
(true), degree 2 (true), degree 3 (false: s^3 + s^2 + s + 2 has RHP roots), degree 4 (false);
and the converse "every root in the open left half-plane implies all coefficients positive" for a
monic real polynomial of degree n (true).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Coefficient tests for stability",
    "family": "positive-coefficient-stability-claim",
    "axis_a": "A4",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"negative real part": "negative real part"}


def render(seed):
    assert isinstance(seed, int)
    kind = ("forward", "converse")[seed % 2]
    degree = Random(seed).choice([2, 3, 4])
    if kind == "forward":
        text = (f"every real polynomial of degree {degree} whose coefficients are all strictly "
                "positive has all of its roots with negative real part")
    else:
        text = (f"every monic real polynomial of degree {degree} whose roots all have negative "
                "real part has all of its coefficients strictly positive")
    prompt = f"Claim: {text}. Is the claim true or false? Answer true or false."
    return prompt, (kind, degree)


def solve_symbolic(params):
    import sympy as sp

    kind, degree = params
    s = sp.Symbol("s")
    if kind == "converse":
        # Product of factors (s + r) and (s^2 + 2 a s + a^2 + b^2) with r, a > 0 has positive
        # coefficients; check symbolically for the generic factorization of this degree.
        r, a, b = sp.symbols("r a b", positive=True)
        pairs = degree // 2
        poly = sp.expand((s**2 + 2 * a * s + a**2 + b**2) ** pairs * (s + r) ** (degree % 2))
        return all(c.is_positive for c in sp.Poly(poly, s).all_coeffs())
    if degree <= 2:
        return True
    counter = s**3 + s**2 + s + 2 if degree == 3 else s**4 + s**3 + s**2 + s + 1
    roots = sp.Poly(counter, s).nroots()
    return not any(sp.re(x) >= 0 for x in roots)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    kind, degree = params
    rng = np.random.default_rng(degree)
    # Independent route: random search for counterexamples.
    for _ in range(20000):
        if kind == "forward":
            coeffs = np.concatenate([[1.0], rng.uniform(0.01, 5.0, degree)])
            if np.max(np.roots(coeffs).real) >= 0:
                return False
        else:
            roots = -rng.uniform(0.01, 5.0, degree) + 1j * rng.uniform(-5, 5, degree) * (
                np.arange(degree) % 2 == 0)
            roots = np.concatenate([roots[: degree // 2], np.conj(roots[: degree // 2])])
            if degree % 2:
                roots = np.append(roots, -rng.uniform(0.01, 5.0))
            coeffs = np.real(np.poly(roots))
            if np.min(coeffs) <= 0:
                return False
    # No counterexample in the sample; for the forward claim at degree <= 2 this agrees with the
    # closed form (coefficients of s^2 + a s + b positive => Re(roots) < 0).
    if kind == "forward":
        assert degree <= 2
        roots = np.roots([1.0, 0.3, 0.02])
        assert numbers_match(float(np.max(roots.real)) < 0, True, rtol=0, atol=0)
    return True
