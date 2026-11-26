"""Time domain feasibility under speed saturation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Time domain feasibility under speed saturation",
    "family": "slew-time",
    "axis_a": "A3",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"inclusive": "Reaching exactly at the terminal time qualifies."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized position servo commands velocity directly, $\\dot x=u$, "
        "with $|u|\\leq2$. It starts at $x(0)=0$. For which integer deadlines $T$ "
        f"from zero through {n + 2}, inclusive, can it reach $x={2 * n}$ by time "
        "$T$ using a piecewise constant command? Give the complete integer set "
        "in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(n, n + 3))


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.optimize import linprog

    allowed = []
    for t in range(n + 3):
        sol = linprog([0.0], A_eq=[[t]], b_eq=[2 * n], bounds=[(-2, 2)])
        if sol.success and close(sol.x[0] * t, 2 * n):
            allowed.append(t)
    return sp.FiniteSet(*allowed)
