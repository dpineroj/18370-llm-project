"""State feedback for a parameterized pole pair. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "State feedback for a parameterized pole pair",
    "family": "companion-polynomial",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"negative state feedback": "The controller subtracts its gain row times the state."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized position plant has $\\dot x=v$, $\\dot v=-{n}v+u$. Design "
        "negative state feedback $u=-a x-b v$ so the closed-loop poles are $-p$ "
        "and $-2p$ for any specified $p>0$. Give the single controller law "
        "$u(x,v)$ as an exact expression in $x,v,p$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    x, v, p = sp.symbols("x v p")
    return -2 * p**2 * x - (3 * p - n) * v


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.signal import place_poles

    x, v, p = sp.symbols("x v p")
    A = np.array([[0.0, 1], [0, -n]])
    B = np.array([[0.0], [1.0]])
    rows = np.array([place_poles(A, B, [-j, -2 * j]).gain_matrix[0] for j in (1, 2, 3)])
    ca = np.polyfit([1, 2, 3], rows[:, 0], 2)
    cb = np.polyfit([1, 2, 3], rows[:, 1], 1)
    assert all(close(q, round(q)) for q in np.r_[ca, cb])
    return -x * sum(round(q) * p ** (2 - i) for i, q in enumerate(ca)) - v * (
        round(cb[0]) * p + round(cb[1])
    )
