"""True/false claims about root-locus construction rules for a concrete loop.

Conventions: config/conventions.md.

For K > 0 the locus branches start (K -> 0+) at the open-loop poles and end (K -> oo) at the
open-loop zeros or along n - m asymptotes. Claims per seed: start at zeros (false), start at
poles (true), number of asymptotes equals n - m (true), branches end at the poles (false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root-locus construction rules",
    "family": "root-locus-rule-claims",
    "axis_a": "A5",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"$K>0$": "$K>0$"}

CLAIMS = (
    ("start_zeros", "every branch of the root locus starts (as $K\\to 0^{+}$) at a zero of $L(s)$"),
    ("start_poles", "every branch of the root locus starts (as $K\\to 0^{+}$) at a pole of $L(s)$"),
    ("asymptotes", "exactly {nm} branches go to infinity along straight-line asymptotes as "
                   "$K\\to\\infty$"),
    ("end_poles", "every branch of the root locus ends (as $K\\to\\infty$) at a pole of $L(s)$"),
)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    key, text = CLAIMS[seed % len(CLAIMS)]
    z = rng.choice([2, 3, 4])
    poles = sorted(rng.sample([0, 1, 5, 6, 8], 3))
    den = "".join("s" if p == 0 else f"(s+{p})" for p in poles)
    prompt = (
        f"For the loop $L(s)=\\dfrac{{K(s+{z})}}{{{den}}}$ with $K>0$, claim: "
        f"{text.replace('{nm}', '2')}. Is the claim true or false? Answer true or false."
    )
    return prompt, (key, z, tuple(poles))


def solve_symbolic(params):
    import sympy as sp

    key, z, poles = params
    s, k = sp.symbols("s K", positive=True)
    char = sp.prod([s + p for p in poles]) + k * (s + z)
    if key in ("start_zeros", "start_poles"):
        start = sorted(sp.Poly(char.subs(k, 0), s).all_roots())
        target = sorted([-p for p in poles]) if key == "start_poles" else [-z]
        return start == sorted(target)
    if key == "asymptotes":
        return len(poles) - 1 == 2
    return False  # with m = 1 < n = 3, two branches go to infinity, not to poles


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    key, z, poles = params
    den, num = np.poly([-p for p in poles]), np.array([1.0, z])

    def roots(k):
        return np.sort_complex(np.roots(np.polyadd(den, k * num)))

    small, big = roots(1e-9), roots(1e9)
    if key == "start_poles":
        return bool(np.allclose(np.sort(small.real), np.sort([-p for p in poles]), atol=1e-6))
    if key == "start_zeros":
        return bool(np.all(np.abs(small + z) < 1e-6))
    far = int(np.sum(np.abs(big) > 1e3))
    if key == "asymptotes":
        return bool(numbers_match(float(far), 2.0, rtol=0, atol=0))
    near_poles = all(np.min(np.abs(big + p)) < 1e-3 for p in poles)
    return bool(near_poles)
