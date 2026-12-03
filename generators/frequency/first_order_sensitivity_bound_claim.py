"""Claim |S(iw)| <= 1 at all frequencies for a simple loop: true or false.

Conventions: config/conventions.md.

L = K/(s + a): |S|^2 = (a^2 + w^2)/((a + K)^2 + w^2) < 1 (true).
L = K/(s(s + a)): |S| > 1 for w^2 > K/2 (false).
L = K/(s + a)^2: |S| > 1 for w^2 > a^2 + K/2 (false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Sensitivity function magnitude",
    "family": "first-order-sensitivity-bound-claim",
    "axis_a": "A6",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"sensitivity": "sensitivity"}

LOOPS = {0: "\\dfrac{K}{s+a}", 1: "\\dfrac{K}{s(s+a)}", 2: "\\dfrac{K}{(s+a)^{2}}"}


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(3)
    prompt = (
        f"For the unity negative-feedback loop with $L(s)={LOOPS[k]}$, where $K>0$ and $a>0$, "
        "consider the sensitivity function $S=1/(1+L)$. Claim: for every $K>0$ and $a>0$, "
        "$|S(i\\omega)|\\leq1$ at every frequency $\\omega$. Is the claim true or false?"
    )
    return prompt, k


def _l(k, s, gain, a):
    return {0: gain / (s + a), 1: gain / (s * (s + a)), 2: gain / (s + a) ** 2}[k]


def solve_symbolic(k):
    import sympy as sp

    w, gain, a = sp.symbols("omega K a", positive=True)
    s = sp.Symbol("s")
    num, den = sp.fraction(sp.cancel(1 / (1 + _l(k, s, gain, a))))
    num, den = num.subs(s, sp.I * w), den.subs(s, sp.I * w)
    # |S| <= 1 everywhere  <=>  gap(w) = |den|^2 - |num|^2 >= 0 for all w > 0.
    gap = sp.expand(sp.expand_complex(den * sp.conjugate(den) - num * sp.conjugate(num)))
    poly = sp.Poly(gap, w)
    if poly.degree() == 0:
        return bool(sp.simplify(poly.coeffs()[0]).is_positive)
    # A negative leading coefficient makes |S| > 1 at high frequency for every K, a.
    lead = sp.simplify(poly.LC())
    assert lead.is_negative
    return False


def solve_numeric(k):
    import numpy as np

    from verify._lib.answer import numbers_match

    w = np.logspace(-3, 3, 200001)
    worst = 0.0
    for gain in (0.1, 1.0, 10.0, 100.0):
        for a in (0.1, 1.0, 10.0):
            S = 1 / (1 + _l(k, 1j * w, gain, a))
            worst = max(worst, float(np.max(np.abs(S))))
    at_limit = numbers_match(worst, 1.0, rtol=1e-12, atol=0)
    return bool(worst < 1 or at_limit)
