"""Does the root locus starting from a complex open-loop pole pair ever enter the RHP?

Conventions: config/conventions.md.

K/(s^2 + 2 a s + w^2): closed-loop real part stays -a for all K (false). Adding a real pole
K/((s^2 + 2 a s + w^2)(s + p)) gives asymptotes at +-60 degrees and a crossing (true). With a
zero, K(s + z)/(s^2 + 2 a s + w^2) the loop stays stable for all K > 0 when z > 0 (false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root locus from complex poles",
    "family": "complex-pair-locus-crossing-decision",
    "axis_a": "A5",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"right half-plane": "right half-plane"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, w2 = rng.choice([(1, 5), (2, 8), (1, 10), (3, 13)])
    kind = seed % 3
    p, z = rng.choice([2, 4, 6]), rng.choice([1, 3, 5])
    quad = f"s^{{2}}+{2 * a}s+{w2}"
    loop = {0: f"\\dfrac{{K}}{{{quad}}}", 1: f"\\dfrac{{K}}{{({quad})(s+{p})}}",
            2: f"\\dfrac{{K(s+{z})}}{{{quad}}}"}[kind]
    prompt = (
        f"Does any branch of the root locus of $L(s)={loop}$ enter the open right half-plane "
        "for some gain $K>0$? Answer true or false."
    )
    return prompt, (a, w2, kind, p, z)


def _char(params, k):
    import numpy as np

    a, w2, kind, p, z = params
    quad = np.array([1.0, 2 * a, w2])
    den = np.polymul(quad, [1.0, p]) if kind == 1 else quad
    num = np.array([1.0, z]) if kind == 2 else np.array([1.0])
    return np.polyadd(den, k * num)


def solve_symbolic(params):
    import sympy as sp

    a, w2, kind, p, z = params
    s, k = sp.symbols("s K", positive=True)
    quad = s**2 + 2 * a * s + w2
    poly = sp.Poly(quad * (s + p) + k if kind == 1 else quad + k * ((s + z) if kind == 2 else 1),
                   s)
    c = poly.all_coeffs()
    if len(c) == 3:  # second order: Hurwitz iff all coefficients positive
        return not all(sp.simplify(ci).is_positive for ci in c)
    # Cubic s^3 + c1 s^2 + c2 s + c3: unstable for K > c1 c2 - c3 at K = 0 slack.
    slack = sp.expand(c[1] * c[2] - c[3])
    return bool(sp.solve(sp.Eq(slack, 0), k)[0] > 0)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    hits = [max(np.roots(_char(params, k)).real) > 1e-9 for k in np.geomspace(1e-3, 1e5, 4001)]
    assert numbers_match(float(len(hits)), 4001.0, rtol=0, atol=0)
    return bool(any(hits))
