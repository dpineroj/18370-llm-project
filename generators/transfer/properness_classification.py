"""Classify a rational transfer function as strictly proper, proper (not strict) or improper.

Conventions: config/conventions.md.

Compare numerator and denominator degrees after cancelling common factors (seeds include a
common factor that hides the true relative degree).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Properness of transfer functions",
    "family": "properness-classification",
    "axis_a": "A2",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
    "choices": ("strictly proper", "proper but not strictly proper", "improper"),
}
CONVENTIONS = {"proper but not strictly proper": "proper but not strictly proper"}


def render(seed):
    import sympy as sp

    assert isinstance(seed, int)
    rng = Random(seed)
    s = sp.Symbol("s")
    target = seed % 3
    while True:
        common = s + rng.randint(1, 6)
        dn = rng.randint(1, 3)
        nn = {0: dn - 1, 1: dn, 2: dn + 1}[target]
        num = sp.prod([s + rng.randint(-4, 6) for _ in range(nn)]) * rng.choice([1, 2, 3])
        den = sp.prod([s + rng.randint(1, 7) for _ in range(dn)])
        if sp.gcd(num, den) == 1:
            break
    n_full, d_full = sp.expand(num * common), sp.expand(den * common)
    prompt = (
        f"Classify $G(s)=\\dfrac{{{sp.latex(n_full)}}}{{{sp.latex(d_full)}}}$ as strictly "
        "proper, proper but not strictly proper, or improper (after cancelling any common "
        "factors). Answer with exactly one of: strictly proper, proper but not strictly proper, "
        "improper."
    )
    return prompt, (str(n_full), str(d_full))


def solve_symbolic(params):
    import sympy as sp

    s = sp.Symbol("s")
    g = sp.cancel(sp.sympify(params[0]) / sp.sympify(params[1]))
    num, den = sp.fraction(g)
    rel = sp.degree(den, s) - sp.degree(num, s)
    if rel > 0:
        return "strictly proper"
    return "proper but not strictly proper" if rel == 0 else "improper"


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    s = sp.Symbol("s")
    num = sp.lambdify(s, sp.sympify(params[0]))
    den = sp.lambdify(s, sp.sympify(params[1]))
    # Independent route: growth rate of |G| at large |s| (slope of log|G| vs log|s|).
    w = np.array([1e5, 1e6])
    mags = np.abs(num(1j * w) / den(1j * w))
    slope = (np.log10(mags[1]) - np.log10(mags[0]))
    rel = -round(slope)
    assert numbers_match(slope, -rel, rtol=0, atol=1e-3)
    if rel > 0:
        return "strictly proper"
    return "proper but not strictly proper" if rel == 0 else "improper"
