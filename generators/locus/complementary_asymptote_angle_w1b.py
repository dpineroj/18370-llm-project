"""Asymptote angle of a negative-gain root locus.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Complementary root locus asymptotes",
    "family": "negative-gain-asymptote-angle-w1b",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {
    "negative gain": "K < 0 root locus",
    "degrees": "angle measured from the positive real axis",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A negative gain root locus ($K<0$) has three open-loop poles and no finite "
        r"zeros. Give the smallest positive angle, in degrees measured from the "
        r"positive real axis, of its asymptotes.",
        3,
    )


def solve_symbolic(n):
    import sympy as sp

    return min(sp.Integer(360) * q / n for q in range(1, n))


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    # For K < 0 the far roots of den + K = 0 lie along the asymptotes.
    den = np.poly([-1.0, -2.0, -3.0][:n])
    roots = np.roots(np.polyadd(den, [0] * n + [-1e9]))
    angles = sorted(np.degrees(np.angle(r - np.mean(np.roots(den)))) % 360 for r in roots)
    positive = [a for a in angles if a > 1]
    assert numbers_match(positive[0], round(positive[0]), atol=0.05, rtol=0)
    return round(positive[0])
