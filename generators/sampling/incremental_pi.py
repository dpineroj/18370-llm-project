"""Digital PI controller in incremental form. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Digital PI controller in incremental form",
    "family": "incremental-pi",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"zero prehistory": "Signals at negative indices are zero."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A sampled servo uses a controller with one-sided transfer "
        f"$U(z)/E(z)=2+{n}/(1-z^{{-1}})$, with zero prehistory. Let $a=e[k]$ and "
        "$b=e[k-1]$. Give the exact command increment $u[k]-u[k-1]$ as an "
        "expression in $a,b$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    a, b = sp.symbols("a b")
    return (n + 2) * a - 2 * b


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    a, b = sp.symbols("a b")
    basis = np.eye(2)
    co = []
    for now, last in basis:
        err = np.array([last, now])
        cmd = 2 * err + n * np.cumsum(err)
        co.append(round(np.diff(cmd)[0]))
    assert close(sum(co), n)
    return co[0] * a + co[1] * b
