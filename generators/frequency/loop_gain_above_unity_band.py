"""Frequency band where a first-order loop has gain above one.

Conventions: config/conventions.md.

L(s) = K/(s + a) with K > a: |L(jw)| > 1 iff w^2 < K^2 - a^2, so the set of w > 0 is
(0, sqrt(K^2 - a^2)); the answer is the exact upper endpoint (the gain crossover).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Gain crossover from the magnitude",
    "family": "loop-gain-above-unity-band",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"$|L(j\\omega)|>1$": "$|L(j\\omega)|>1$"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a, k = rng.randint(1, 6), rng.randint(2, 15)
        if k > a and int((k * k - a * a) ** 0.5) ** 2 != k * k - a * a:
            break
    prompt = (
        f"For $L(s)=\\dfrac{{{k}}}{{s+{a}}}$, the set of frequencies $\\omega>0$ with "
        "$|L(j\\omega)|>1$ is an interval $(0,\\omega_{c})$. Find $\\omega_{c}$ in rad/s exactly."
    )
    return prompt, (a, k)


def solve_symbolic(params):
    import sympy as sp

    a, k = params
    w = sp.Symbol("omega", positive=True)
    region = sp.solve_univariate_inequality(k**2 / (w**2 + a**2) > 1, w, relational=False)
    return region.end


def solve_numeric(params):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, k = params
    wc = brentq(lambda w: abs(k / (1j * w + a)) - 1, 1e-9, 10 * k, xtol=1e-15)
    assert numbers_match(abs(k / (1j * wc * 0.5 + a)) > 1, True, rtol=0, atol=0)
    return wc
