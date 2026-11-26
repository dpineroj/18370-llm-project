"""Well-posedness of instantaneous interconnections. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Well-posedness of instantaneous interconnections",
    "family": "feedthrough-consistency",
    "axis_a": "A1",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"instantaneous": "No sample delay."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized continuous-time plant satisfies $\\dot x=-x+u$, $y=x+{n}u$ and "
        f"instantaneous positive feedback $u=r+y/{n}$. At time zero $x(0)=0$ and "
        f"$r(0)=1$. Does this interconnection admit a finite real pair of "
        f"simultaneous values for $u(0),y(0)$? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    u, y = sp.symbols("u y")
    return bool(sp.linsolve([y - n * u, u - 1 - y / n], (u, y)))


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    M = np.array([[-n, 1], [1, -1 / n]])
    b = np.array([0.0, 1.0])
    sol = np.linalg.lstsq(M, b, rcond=None)[0]
    return numbers_match(float(np.linalg.norm(M @ sol - b)), 0, atol=1e-9, rtol=0)
