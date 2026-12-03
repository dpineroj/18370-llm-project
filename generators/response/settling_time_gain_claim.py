"""Does raising K keep shortening the settling-time estimate 4/sigma? True/false claims.

Conventions: config/conventions.md.

L = K/(s(s + a)): poles -a/2 +- sqrt(a^2/4 - K). For K < a^2/4 the slow pole moves left as K grows
(sigma rises); for K > a^2/4 the pair has fixed real part -a/2, so 4/sigma = 8/a stops changing.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Gain and settling time",
    "family": "settling-time-gain-claim",
    "axis_a": "A5",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"settling time": "settling time"}

CLAIMS = {
    0: "increasing $K$ always shortens the estimate, for every $K>0$",
    1: "once $K$ exceeds $a^{2}/4$, further increases in $K$ leave the estimate unchanged",
    2: "for $0<K<a^{2}/4$, increasing $K$ lengthens the estimate",
}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind, a = rng.randrange(3), rng.choice([2, 4, 6])
    prompt = (
        f"For the unity negative-feedback loop with $L(s)=\\dfrac{{K}}{{s(s+{a})}}$, $K>0$, the "
        "2% settling time of the closed-loop step response is estimated by $4/\\sigma$, where "
        "$-\\sigma$ is the real part of the slowest closed-loop pole. Let "
        f"$a={a}$. Claim: {CLAIMS[kind]}. Is the claim true or false?"
    )
    return prompt, (kind, a)


def solve_symbolic(params):
    import sympy as sp

    kind, a = params
    K = sp.Symbol("K", positive=True)
    k_c = sp.Rational(a * a, 4)
    sigma_over = a / sp.Integer(2) - sp.sqrt(sp.Rational(a * a, 4) - K)  # K < a^2/4
    d_over = sp.diff(sigma_over, K)
    rising_below = bool(sp.simplify(d_over.subs(K, k_c / 2)) > 0)
    sigma_under = sp.Rational(a, 2)  # K > a^2/4: constant
    flat_above = bool(sp.diff(sigma_under, K) == 0)
    if kind == 0:
        return bool(rising_below and not flat_above)
    if kind == 1:
        return flat_above
    return bool(not rising_below)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    kind, a = params
    k_c = a * a / 4

    def sigma(k):
        return float(min(-np.roots([1.0, a, k]).real))

    below = [sigma(k) for k in np.linspace(0.05 * k_c, 0.95 * k_c, 50)]
    above = [sigma(k) for k in np.linspace(1.05 * k_c, 20 * k_c, 50)]
    rising_below = bool(np.all(np.diff(below) > 0))
    flat_above = bool(all(numbers_match(s, a / 2, rtol=1e-9, atol=0) for s in above))
    return {0: bool(rising_below and not flat_above), 1: flat_above,
            2: bool(not rising_below)}[kind]
