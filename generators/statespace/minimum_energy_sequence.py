"""Minimum-energy finite-horizon input. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Minimum-energy finite-horizon input",
    "family": "minimum-energy-sequence",
    "axis_a": "A7",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {
    "input energy": "Sum of the three squared scalar commands.",
    "initial state": "Zero initial position and velocity.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A dimensionless sampled system has zero initial state and updates "
        f"$p[k+1]=p[k]+v[k]$, $v[k+1]=v[k]+u[k]$. Reach $p[3]={2 * n}$, $v[3]=0$ using "
        f"three real commands. Minimize input energy $u[0]^2+u[1]^2+u[2]^2$. Give the "
        f"exact optimal first command $u[0]$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # At the endpoint 2u0+u1=2n and u0+u1+u2=0. Minimize the reduced quadratic.
    u = sp.Symbol("u")
    v = 2 * n - 2 * u
    w = -u - v
    return sp.solve(sp.diff(u * u + v * v + w * w, u), u)[0]


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    a = np.array([[1, 1], [0, 1]])
    b = np.array([0, 1])
    reach = np.column_stack((a @ a @ b, a @ b, b))
    target = [2 * n, 0]
    commands = np.linalg.lstsq(reach, target, rcond=None)[0]
    assert numbers_match(np.linalg.norm(reach @ commands - target), 0, rtol=0, atol=1e-10)
    return commands[0]
