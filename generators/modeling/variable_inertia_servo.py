"""Momentum balance in a variable-inertia servo. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Momentum balance in a variable-inertia servo",
    "family": "variable-inertia-servo",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {
    "angular momentum": "The stated torque equals the time derivative of inertia times speed."
}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"In normalized units a flywheel has prescribed inertia $J(t)={n}+t$ and "
        "angular momentum $J(t)v(t)$. Net torque equals its time derivative. A "
        "servo commands torque $u=-2(v-1)+1$, with no other torques. For two "
        "trajectories subjected to this same control law, their initial speed "
        "difference at $t=0$ is one. Give their exact signed speed difference at "
        "$t\\geq0$ as a function of $t$, using the same trajectory order as "
        "initially.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t")
    return n**3 / (n + t) ** 3


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.integrate import solve_ivp

    t = sp.Symbol("t")
    end = solve_ivp(
        lambda time, p: 1 - 2 * (p / (n + time) - 1), (0, n), [2 * n, n], rtol=1e-10, atol=1e-12
    ).y[:, -1]
    ratio = (end[0] - end[1]) / (2 * n)
    power = -np.log2(ratio)
    assert close(power, round(power))
    return (n / (n + t)) ** round(power)
