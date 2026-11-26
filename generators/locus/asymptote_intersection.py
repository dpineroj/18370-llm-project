"""Root-locus asymptote centroid. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root-locus asymptote centroid",
    "family": "asymptote-intersection",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "positive-gain": "Continuous-time locus for 1+KL=0.",
    "finite zero": "Single listed zero.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A positive-gain root locus has three simple open-loop poles at minus "
        f"{n + 1}, minus {n + 2}, and minus {n + 3} and one finite zero at minus {n}, "
        f"all in inverse seconds. There are no other poles or zeros. Give the "
        f"real-axis intersection of its infinite-branch asymptotes in inverse "
        f"seconds.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    return Fraction(-(3 * n + 6) + n, 2)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    den = np.poly([-n - 1, -n - 2, -n - 3])
    den[-2:] += 1e8 * np.array([1, n])
    poles = np.roots(den)
    p = poles[np.argmax(poles.imag)]
    estimate = p.real
    # Centroid is a half-integer because the three poles and one zero are integers.
    assert numbers_match(2 * estimate, round(2 * estimate), rtol=0, atol=1e-5)
    return round(2 * estimate) / 2
