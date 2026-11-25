"""Positive-gain root locus. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Positive-gain root locus",
    family="locus-breakaway-abscissa",
    axis_a="A5",
    axis_b="B1",
    axis_c="C2",
    axis_d="D1",
)
CONVENTIONS = {
    "unity negative feedback": "positive-gain locus",
    "between the two open-loop poles": "selects breakaway",
    "$L(s)=": "The displayed poles and zero specify the whole open loop.",
    "Starting at $K=0$": "Follow increasing gains from the original poles.",
    "inverse seconds": "The answer is the s-coordinate, not the gain.",
}


def render(seed):
    c = Random(seed).randint(5, 12)
    a, b = c - 4, c - 1
    assert 0 < a < b < c and -b < -c + 2 < -a
    return (
        f"In a continuous-time unity negative feedback loop, "
        f"$L(s)=K(s+{c})/[(s+{a})(s+{b})]$. Starting at $K=0$, increase the real gain. "
        "Where do the closed-loop poles first meet between the two open-loop poles and "
        "leave the real axis? Give the exact pole location in inverse seconds.",
        (a, b, c),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, c = params
    # Stationarity of K(s) gives (s+c)^2=(c-a)(c-b).
    return -c + sp.sqrt((c - a) * (c - b))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b, c = params

    def discriminant(k):
        return (a + b + k) ** 2 - 4 * (a * b + k * c)

    vertex = 2 * c - a - b
    assert discriminant(0) > 0 > discriminant(vertex)
    k = brentq(discriminant, 0, vertex)
    pole = -(a + b + k) / 2
    assert numbers_match(np.polyval([1, a + b + k, a * b + k * c], pole), 0, atol=1e-10, rtol=0)
    return pole
