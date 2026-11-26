"""Lag compensator from two gain plateaus. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Lag compensator from two gain plateaus",
    "family": "lag-plateaus",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"high-frequency gain": "Limit along the positive imaginary axis."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized loop-shaping design requires a first-order compensator "
        "$C(s)=k(s+2)/(s+p)$, $k,p>0$. Impose high-frequency gain one and DC "
        f"gain {n}. Give the designed compensator $C(s)$ as one reduced rational "
        "function.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    return (s + 2) / (s + sp.Rational(2, n))


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.optimize import root

    s = sp.Symbol("s")

    def residual(v):
        k, p = v
        return [2 * k / p - n, k - 1]

    sol = root(residual, [1.0, 1 / n])
    k, p = sol.x
    assert sol.success and close(n * p, 2)
    return round(k) * (s + 2) / (s + sp.Rational(round(n * p), n))
