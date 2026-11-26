"""Integer gains in a root-locus settling strip. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Integer gains in a root-locus settling strip",
    "family": "strip-membership",
    "axis_a": "A5",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"strict": "Boundary poles are excluded."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized unity negative feedback servo has $L(s)=K/[s(s+{2 * n})]$. "
        "Follow both positive-gain locus branches. At which integer gains $K$ "
        f"from ${n * n - 4}$ to ${n * n + 4}$ inclusive do both roots lie in the strict "
        f"vertical strip $-{n + 1}<\\mathrm{{Re}}(s)<-{n - 1}$? Give the integer set "
        "in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(n * n, n * n + 5))


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    ok = []
    for k in range(n * n - 4, n * n + 5):
        roots = np.roots([1, 2 * n, k])
        distance = max(abs(roots.real + n))
        if distance < 1 and not close(distance, 1):
            ok.append(k)
    return sp.FiniteSet(*ok)
