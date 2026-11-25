"""Robust cubic stability interval. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Robust cubic stability interval",
    family="robust-cubic-gain-bound",
    axis_a="A4",
    axis_b="B4",
    axis_c="C3",
    axis_d="D1",
)
CONVENTIONS = {
    "unity negative feedback": "characteristic equation 1+L=0",
    "constant but unknown": "one gain for the closed parameter interval",
    "strictly negative real part": "marginal roots excluded",
    "$L(s)=": "The displayed factors include the origin pole and fixed pole.",
    "$p$": "Real uncertain plant parameter in the stated closed interval.",
    "real gains": "K is constant and shared by all plants.",
    "excluding both endpoints": "The reported U is a supremum.",
}


def render(seed):
    rng = Random(seed)
    a, lo = rng.randint(2, 5), rng.randint(2, 6)
    hi = lo + rng.randint(2, 5)
    assert 0 < lo < hi and a > 0
    return (
        f"A continuous-time unity negative feedback loop has $L(s)=K/[s(s+{a})(s+p)]$, "
        f"where $p$ is constant but unknown in $[{lo},{hi}]$. Find the range of real "
        "gains for which every characteristic root has strictly negative real part for "
        "every allowed $p$. The range has the form $0<K<U$, excluding both endpoints. "
        "Give the exact upper endpoint $U$.",
        (a, lo, hi),
    )


def solve_symbolic(params):
    a, lo, hi = params
    # The Routh first column is 1, a+p, ap-K/(a+p), K.
    assert a * (a + 2 * lo) > 0
    return a * lo * (a + lo)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, lo, hi = params
    bounds = []
    for p in np.linspace(lo, hi, 5):

        def abscissa(k, p=p):
            return np.roots([1, a + p, a * p, k]).real.max()

        bound = brentq(abscissa, 0.1, 4 * (a + hi) ** 3, xtol=1e-12)
        assert numbers_match(abscissa(bound), 0, atol=1e-10, rtol=0)
        bounds.append(bound)
    assert np.all(np.diff(bounds) > 0)
    return min(bounds)
