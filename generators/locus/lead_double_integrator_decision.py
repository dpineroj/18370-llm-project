"""Is a double-integrator loop with a lead (or lag) compensator stable for every K > 0?

Conventions: config/conventions.md.

L = K(s + z)/(s^2 (s + p)): s^3 + p s^2 + K s + K z; Routh needs p K > K z, i.e. p > z (lead,
stable for all K, true). With p < z (lag) it is unstable for every K (false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Compensating a double integrator",
    "family": "lead-double-integrator-decision",
    "axis_a": "A5",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"every gain": "every gain"}

PAIRS = ((1, 10), (10, 1), (2, 5), (5, 2), (1, 4), (3, 1))


def render(seed):
    assert isinstance(seed, int)
    z, p = PAIRS[Random(seed).randrange(len(PAIRS))]
    prompt = (
        f"Is the unity-feedback loop $L(s)=\\dfrac{{K(s+{z})}}{{s^{{2}}(s+{p})}}$ stable for "
        "every gain $K>0$? Answer true or false."
    )
    return prompt, (z, p)


def solve_symbolic(params):
    import sympy as sp

    z, p = params
    k = sp.Symbol("K", positive=True)
    # Routh first column for s^3 + p s^2 + K s + K z: 1, p, (p K - K z)/p, K z.
    col = [sp.Integer(p), (p * k - k * z) / p, k * z]
    return all(sp.simplify(c).is_positive for c in col)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    z, p = params
    ok = [max(np.roots([1.0, p, k, k * z]).real) < 0 for k in np.geomspace(1e-3, 1e4, 300)]
    assert numbers_match(float(len(ok)), 300.0, rtol=0, atol=0)
    return bool(all(ok))
