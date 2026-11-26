"""Filtered derivative high-frequency noise specification. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Filtered derivative high-frequency noise specification",
    "family": "noise-plateau",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"measurement noise": "Added to the measured output only."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized controller applies $u={n}(r-y_m)-K s y_m/(1+s/{n})$ in the "
        f"Laplace domain. During a sensor bench test both the true output and "
        f"reference are held at zero and measurement noise is added to $y_m$. Choose "
        f"$K>0$ so the limiting magnitude from noise to command at infinite frequency "
        f"equals {3 * n}. Give $K$ as one integer.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s, K = sp.symbols("s K", positive=True)
    gain = sp.limit(n + K * s / (1 + s / n), s, sp.oo)
    return sp.solve(gain - (3 * n), K)[0]


def solve_numeric(n):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    w = 1j * 1e9 * n

    def residual(k):
        return abs(-n - k * w / (1 + w / n)) - (3 * n)

    k = brentq(residual, 0, 5)
    assert numbers_match(k, round(k), atol=1e-8, rtol=0)
    return round(k)
