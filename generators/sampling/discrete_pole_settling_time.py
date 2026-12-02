"""Settling-time estimate from a dominant real z-plane pole.

Conventions: config/conventions.md.

z = e^{s T}: sigma = -ln(z)/T, so the 2% estimate 4/sigma = 4 T / (-ln z).
"""

import math
from random import Random

META = {
    "target_section": "q2",
    "topic": "Settling time of sampled systems",
    "family": "discrete-pole-settling-time",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {"4/\\sigma": "4/\\sigma"}


def _rounding_safe(value, sig=4, margin=0.05):
    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        z, t = rng.choice([0.8, 0.9, 0.7, 0.95, 0.6]), rng.choice([0.1, 0.05, 0.2, 0.01])
        if _rounding_safe(4 * t / -math.log(z)):
            break
    prompt = (
        f"A sampled closed loop with sampling period $T={t:g}$ s has a dominant real pole at "
        f"$z={z:g}$. Mapping it to the s-plane with $z=e^{{sT}}$ and using the 2% settling-time "
        "estimate $4/\\sigma$, what settling time in seconds does this give? Give 4 "
        "significant figures."
    )
    return prompt, (z, t)


def solve_symbolic(params):
    import sympy as sp

    z, t = (sp.nsimplify(v) for v in params)
    sigma = -sp.log(z) / t
    return sp.N(4 / sigma, 30)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    z, t = params
    # Envelope of the sampled mode z^k: count the time until it drops to e^{-4}.
    k = np.arange(0, 100000)
    env = z**k
    s = np.log(z) / t
    assert numbers_match(float(np.exp(s * t)), z, rtol=1e-12, atol=0)
    kstar = np.log(np.exp(-4.0)) / np.log(z)
    assert env[int(np.floor(kstar))] >= np.exp(-4.0) >= env[int(np.ceil(kstar))]
    return float(kstar * t)
