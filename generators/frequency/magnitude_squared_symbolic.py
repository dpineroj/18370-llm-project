"""Squared magnitude of a frequency response as a rational function of omega.

Conventions: config/conventions.md.

L(s) = K(s + z)/(s(s + p)) gives |L(jw)|^2 = K^2 (w^2 + z^2)/(w^2 (w^2 + p^2)), with K symbolic
and numeric z, p.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Frequency response magnitude",
    "family": "squared-magnitude-symbolic",
    "axis_a": "A6",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"$\\omega>0$": "$\\omega>0$"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    z, p = rng.sample([1, 2, 3, 4, 5, 10], 2)
    prompt = (
        f"For $L(s)=\\dfrac{{K(s+{z})}}{{s(s+{p})}}$ with a real constant $K$, find "
        "$|L(j\\omega)|^{2}$ for $\\omega>0$ as a single rational expression in $\\omega$ and $K$."
    )
    return prompt, (z, p)


def solve_symbolic(params):
    import sympy as sp

    z, p = params
    w = sp.Symbol("omega", positive=True)
    k = sp.Symbol("K", real=True)
    val = k * (sp.I * w + z) / (sp.I * w * (sp.I * w + p))
    return sp.factor(sp.simplify(val * sp.conjugate(val)))


def solve_numeric(params):
    import sympy as sp

    from verify._lib.answer import numbers_match

    z, p = params
    w = sp.Symbol("omega", positive=True)
    k = sp.Symbol("K", real=True)
    # Independent route: product of factor magnitudes, checked at sample points numerically.
    expr = sp.factor(k**2 * (w**2 + z**2) / (w**2 * (w**2 + p**2)))
    for wv, kv in ((0.3, 2.0), (4.0, -1.5)):
        num = abs(kv * (1j * wv + z) / (1j * wv * (1j * wv + p))) ** 2
        assert numbers_match(float(expr.subs({w: wv, k: kv})), num, rtol=1e-12, atol=0)
    return expr
