"""One-step quadratic contraction bound. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "One-step quadratic contraction bound",
    "family": "metric-contraction",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {
    "every nonzero state": "Strict contraction in every direction.",
    "Euclidean": "Use the unweighted sum of squares.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A dimensionless autonomous sampled system updates $(x,y)$ to $(g "
        f"y,x/{n})$, with real $g\\geq0$. For every nonzero state require the "
        f"Euclidean energy $x^2+y^2$ to decrease strictly on each tick. The "
        f"admissible gains are $0\\leq g<U$. Give the exact excluded upper endpoint "
        f"$U$.",
        n,
    )


def solve_symbolic(n):
    # Vnext=x?/n?+g?y?. The y-axis forces g<1 and this also suffices.
    return 1


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def norm(g):
        return np.linalg.svd([[0, g], [1 / n, 0]], compute_uv=False)[0]

    u = brentq(lambda g: norm(g) - 1, 0.1, 3)
    assert numbers_match(norm(u), 1, rtol=0, atol=1e-12)
    return u
