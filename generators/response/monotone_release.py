"""Initial velocities for a monotone mechanical release. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Initial velocities for a monotone mechanical release",
    "family": "monotone-release",
    "axis_a": "A3",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {
    "unforced": "Homogeneous motion after release.",
    "never increasing": "Zero instantaneous slope is allowed.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"An unforced mass obeys $\\ddot x+{2 * n}\\dot x+{n * n}x=0$ in normalized "
        f"units. Initially $x=1$ and the velocity $v$ is an integer between $-{2 * n}$ "
        f"and ${2 * n}$, inclusive. Find all $v$ for which $x(t)$ is nonnegative and "
        f"never increasing for every $t\\geq0$. Give the complete integer set in "
        f"increasing order, including any admissible endpoints.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # x=(1+(v+n)t)exp(-nt). Nonnegativity requires v+n>=0; monotonicity then needs v<=0.
    return sp.FiniteSet(*range(-n, 1))


def solve_numeric(n):
    import numpy as np
    import sympy as sp
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    a = np.array([[0, 1], [-n * n, -2 * n]])
    # Outside the allowed range, positive v fails at zero; v<=-n-1 crosses by t=1.
    trans = expm(2 * a)
    valid = [v for v in range(-2 * n, 2 * n + 1) if v <= 0 and (trans @ np.array([1, v]))[0] >= 0]
    assert numbers_match((trans @ np.array([1, -n]))[0], np.exp(-2 * n), rtol=1e-9, atol=1e-14)
    return sp.FiniteSet(*valid)
