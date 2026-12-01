"""Decide whether a quartic with positive coefficients is Hurwitz.

Conventions: config/conventions.md.

s^4 + a3 s^3 + a2 s^2 + a1 s + a0, all coefficients positive (so the coefficient test alone
does not settle it). Routh: Hurwitz iff a3 a2 > a1 and a1 (a3 a2 - a1) > a3^2 a0. Seeds give
both outcomes.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Routh-Hurwitz decision for a quartic",
    "family": "positive-quartic-hurwitz-decision",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"negative real part": "negative real part"}


def _hurwitz(a3, a2, a1, a0):
    return a3 * a2 > a1 and a1 * (a3 * a2 - a1) > a3 * a3 * a0


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    want = seed % 2 == 0
    while True:
        a3, a2, a1, a0 = (rng.randint(1, 12) for _ in range(4))
        d2 = a1 * (a3 * a2 - a1) - a3 * a3 * a0
        if d2 == 0 or a3 * a2 == a1 or _hurwitz(a3, a2, a1, a0) != want:
            continue
        break
    prompt = (
        f"Does every root of $s^{{4}}+{a3}s^{{3}}+{a2}s^{{2}}+{a1}s+{a0}$ have negative real "
        "part? Answer true or false."
    )
    return prompt, (a3, a2, a1, a0)


def solve_symbolic(params):
    import sympy as sp

    a3, a2, a1, a0 = params
    s = sp.Symbol("s")
    poly = sp.Poly(s**4 + a3 * s**3 + a2 * s**2 + a1 * s + a0, s)
    # Exact: count roots in the closed right half-plane via the Routh-Hurwitz minors.
    h = sp.Matrix([[a3, a1, 0, 0], [1, a2, a0, 0], [0, a3, a1, 0], [0, 1, a2, a0]])
    minors = [h[:k, :k].det() for k in range(1, 5)]
    assert poly.degree() == 4
    return bool(all(m > 0 for m in minors))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    roots = np.roots([1.0, *map(float, params)])
    worst = float(np.max(roots.real))
    assert not numbers_match(worst, 0.0, rtol=0, atol=1e-9)
    return bool(worst < 0)
