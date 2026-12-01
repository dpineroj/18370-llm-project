"""Classify a first-order compensator as lead or lag.

Conventions: config/conventions.md.

C(s) = k(s + z)/(s + p) with k, z, p > 0, z != p. The phase atan(w/z) - atan(w/p) is positive for
all w > 0 iff z < p (lead) and negative iff z > p (lag).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Lead and lag compensators",
    "family": "lead-lag-classification",
    "axis_a": "A8",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D1",
    "choices": ("lead", "lag"),
}
CONVENTIONS = {"$\\angle C(j\\omega)$": "$\\angle C(j\\omega)$"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    k = rng.choice([1, 2, 5, 10])
    z, p = rng.sample([0.1, 0.5, 1, 2, 4, 10, 20], 2)
    prompt = (
        f"Classify $C(s)=\\dfrac{{{k}(s+{z:g})}}{{s+{p:g}}}$ as a lead compensator or a lag "
        "compensator, meaning whether its phase $\\angle C(j\\omega)$ is positive or negative "
        "for every $\\omega>0$. Answer with exactly one of: lead, lag."
    )
    return prompt, (k, str(z), str(p))


def solve_symbolic(params):
    import sympy as sp

    _, z, p = params
    w = sp.Symbol("w", positive=True)
    phase = sp.atan(w / sp.Rational(z)) - sp.atan(w / sp.Rational(p))
    # The phase has one sign for every w > 0 (it is 0 only at w -> 0+ and w -> oo).
    return "lead" if phase.subs(w, 1) > 0 else "lag"


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    k, z, p = params[0], float(params[1]), float(params[2])
    w = np.geomspace(1e-4, 1e4, 20001)
    phase = np.angle(k * (1j * w + z) / (1j * w + p))
    assert numbers_match(float(np.min(np.abs(phase))), 0.0, rtol=0, atol=1e-2)
    return "lead" if np.all(phase > 0) else "lag"
