"""Finite escape of nonlinear trajectories. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Finite escape of nonlinear trajectories",
    "family": "finite-escape",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"finite": "Bounded real state throughout the closed interval."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"The normalized positive-feedback model $\\dot x=x^2$ starts at integer "
        f"$x(0)=m$ with $-2\\leq m\\leq {n + 1}$. For which $m$ does its forward "
        f"trajectory stay finite throughout the closed interval $0\\leq t\\leq 1/{n}$, "
        f"including its endpoint? Give the set of integers in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(-2, n))


def solve_numeric(n):
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    # Positive states escape when the reciprocal state first reaches zero.
    allowed = []
    for m in range(-2, n + 2):
        if m <= 0:
            allowed.append(m)
            continue
        end = solve_ivp(lambda t, y: [-1.0], (0, 1 / n), [1 / m]).y[0, -1]
        if end > 0 and not numbers_match(end, 0, rtol=0, atol=1e-12):
            allowed.append(m)
    return sp.FiniteSet(*allowed)
