"""Conservation in a two-body thermal model. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Conservation in a two-body thermal model",
    "family": "isolated-heat-balance",
    "axis_a": "A1",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {
    "thermally isolated": "No external heat flow.",
    "linear invariant": "Conserved for all initial temperatures.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"Two bodies are thermally isolated from their surroundings. Their heat "
        f"capacities are 2 and {2 * n} J/K. Heat flows from body 1 to body 2 at a rate "
        f"of 3 W/K times their temperature difference. Justify the existence of a "
        f"conserved mean by finding the linear invariant $aT_1+bT_2$ that equals the "
        f"common temperature when $T_1=T_2$. Show the heat balance "
        "and end with the exact coefficient $b$.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    return Fraction(n, n + 1)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    # A left eigenvector at zero supplies the conserved weights.
    a = np.array([[-1.5, 1.5], [1.5 / n, -1.5 / n]])
    vals, vecs = np.linalg.eig(a.T)
    v = vecs[:, np.argmin(abs(vals))]
    v = v / v.sum()
    assert numbers_match(np.linalg.norm(v @ a), 0, rtol=0, atol=1e-12)
    return v[1]
