"""Compare 2% settling-time estimates of two pole configurations.

Conventions: config/conventions.md.

With the estimate T_s = 4/sigma (sigma = distance of the dominant poles from the imaginary axis),
the configuration with the larger sigma settles faster, regardless of the oscillation
frequency. Seeds put the larger imaginary part on the slower system.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Settling time from pole locations",
    "family": "settling-time-pole-comparison",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D4",
    "choices": ("A", "B"),
}
CONVENTIONS = {"$4/\\sigma$": "$4/\\sigma$"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    s1, s2 = rng.sample([0.5, 1, 1.5, 2, 3, 4], 2)
    w2 = rng.choice([5, 8, 10, 12])
    first = seed % 2 == 0
    a_text = f"$s={-s1:g}$" if first else f"$s={-s1:g}\\pm {w2}j$"
    b_text = f"$s={-s2:g}\\pm {w2}j$" if first else f"$s={-s2:g}$"
    prompt = (
        f"Two stable systems have dominant closed-loop poles at (A) {a_text} and (B) {b_text}. "
        "Using the standard 2% settling-time estimate $4/\\sigma$, where $\\sigma$ is the "
        "distance of the dominant poles from the imaginary axis, which system settles faster? "
        "Answer with exactly one of: A, B."
    )
    return prompt, (s1, s2)


def solve_symbolic(params):
    import sympy as sp

    s1, s2 = (sp.nsimplify(x) for x in params)
    return "A" if 4 / s1 < 4 / s2 else "B"


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    s1, s2 = params
    t = np.linspace(0, 20, 20001)
    env = [np.exp(-s * t) for s in (s1, s2)]
    ts = [float(t[np.argmax(e < 0.02)]) for e in env]
    assert numbers_match(ts[0] * s1, 3.912, rtol=1e-2, atol=0)
    return "A" if ts[0] < ts[1] else "B"
