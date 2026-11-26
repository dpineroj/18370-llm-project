"""Anti-windup switching with a pre-update log. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Anti-windup switching with a pre-update log",
    "family": "clamp-log-indices",
    "axis_a": "A10",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"strict clipping": "Equality at a rail does not count as clipping."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized sampled PI valve has rails 0 and {n}, initial integral "
        f"contribution $I[0]={n - 1}$, and $v[k]=I[k]+e[k]$. The output clips "
        "$v[k]$ to the rails. For strict clipping, freeze $I$ only when the "
        "error pushes farther beyond the violated rail; otherwise set "
        "$I[k+1]=I[k]+2e[k]$. At equality always integrate. The errors at ticks "
        "0 through 5 are $1,1,-2,-2,2,2$. A logger marks a tick only when its "
        "pre-update raw command strictly exceeds the upper rail. Give the set of "
        "marked tick indices in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # The equality at tick zero raises the integrator to n+1. Tick one freezes.
    # At tick three the raw command is n-5. A lower-rail freeze there leaves
    # the final raw command at n+3; otherwise the final raw command is n-1.
    return sp.FiniteSet(1, 5) if n < 5 else sp.FiniteSet(1)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # Use actuator mismatch to detect outward integration.
    e = np.array([1, 1, -2, -2, 2, 2])
    state = n - 1
    delta = []
    for val in e:
        requested = state + val
        mismatch = requested - np.clip(requested, 0, n)
        delta.append(mismatch)
        if mismatch * val <= 0:
            state += 2 * val
    assert close(delta[0], 0)
    return sp.FiniteSet(*(i for i, d in enumerate(delta) if d > 0))
