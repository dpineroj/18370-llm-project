"""Tuning a passive dynamic vibration absorber. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Tuning a passive dynamic vibration absorber",
    "family": "tuned-absorber",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {
    "undamped": "Both masses and springs are ideal.",
    "harmonic": "Seek the steady forced particular solution.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A 2 kg primary mass on a 3 N/m spring is driven by a harmonic force at {n} "
        f"rad/s. Attach a 1 kg auxiliary mass to the primary by an undamped spring of "
        f"stiffness $k>0$. For the harmonic particular solution require exactly zero "
        f"primary displacement amplitude and a nonzero auxiliary motion. Give the "
        f"exact $k$ in N/m.",
        n,
    )


def solve_symbolic(n):
    # Auxiliary balance with primary amplitude zero requires (k-m*w?)Xaux=0.
    return n * n


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def primary(k):
        matrix = np.array([[3 + k - 2 * n * n, -k], [-k, k - n * n]])
        return np.linalg.solve(matrix, [1, 0])[0]

    k = brentq(primary, n * n - 0.05, n * n + 0.05)
    assert numbers_match(primary(k), 0, rtol=0, atol=1e-12)
    return k
