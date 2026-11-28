"""Root-locus asymptote centroid with two finite zeros.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus asymptotes",
    "family": "asymptote-centroid-two-zeros",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"positive gain": "K > 0 root locus"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"The positive gain root locus of $1+K\,\dfrac{(s+1)(s+3)}{s(s+2)(s+4)(s+6)}=0$ has two "
        r"branches that go to infinity along asymptotes. Give the exact real-axis point where "
        r"the asymptotes meet.",
        ((1, 3), (0, 2, 4, 6)),
    )


def solve_symbolic(params):
    import sympy as sp

    zeros, poles = params
    return sp.Rational(-sum(poles) + sum(zeros), len(poles) - len(zeros))


def solve_numeric(params):
    import numpy as np

    zeros, poles = params
    den = np.poly([-p for p in poles])
    num = np.poly([-z for z in zeros])
    # Sum of roots read from expanded polynomial coefficients.
    centroid = (-den[1] + num[1]) / (len(poles) - len(zeros))
    from verify._lib.answer import numbers_match

    assert numbers_match(sum(np.roots(den)).real, -den[1], atol=1e-9, rtol=0)
    return centroid
