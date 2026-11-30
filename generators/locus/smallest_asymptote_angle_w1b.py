"""Smallest positive asymptote angle of a root locus.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus asymptote angles",
    "family": "smallest-asymptote-angle-w1b",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "positive gain": "K > 0 root locus",
    "degrees": "angle measured from the positive real axis",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A positive gain root locus has five open-loop poles and one finite open-loop "
        r"zero, with no cancellations. Give the smallest positive angle, in degrees "
        r"measured from the positive real axis, of its asymptotes.",
        (5, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    n, m = params
    return sp.Integer(180) / (n - m)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    n, m = params
    den = np.poly(-np.arange(1.0, n + 1))
    num = np.poly(-np.arange(n + 1.0, n + m + 1))
    roots = np.roots(np.polyadd(den, 1e12 * np.concatenate([[0] * (n - m), num])))
    far = roots[np.argsort(-abs(roots))][: n - m]
    centre = (np.sum(np.roots(den)) - np.sum(np.roots(num))) / (n - m)
    angles = sorted(np.degrees(np.angle(r - centre)) % 360 for r in far)
    assert numbers_match(angles[0], round(angles[0]), atol=0.5, rtol=0)
    return round(angles[0])
