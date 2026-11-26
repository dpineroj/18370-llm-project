"""Model matching in the command channel. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Model matching in the command channel",
    "family": "command-prefilter",
    "axis_a": "A2",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"initial rest": "Transfers describe the zero-state response."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "At initial rest a stable inner servo has command-to-position transfer "
        f"$T(s)={n}/(s+{n})$. Design a stable proper series command compensator "
        "$F(s)$ so that $T(s)F(s)=1/(s+1)$ identically. Give the reduced "
        "rational function $F(s)$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    return (s + n) / (n * (s + 1))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    s = sp.Symbol("s")
    p = np.array([0.0, 2.0])
    needed = (p + n) / ((p + 1) * n)
    slope, bias = np.linalg.solve(np.column_stack((p, np.ones(2))), needed * (p + 1))
    assert close(n * slope, 1) and close(bias, 1)
    return (sp.Rational(round(n * slope), n) * s + round(bias)) / (s + 1)
