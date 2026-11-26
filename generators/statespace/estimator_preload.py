"""Estimator preload with feedthrough. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Estimator synchronization from measurements with feedthrough",
    "family": "estimator-preload",
    "axis_a": "A7",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"same-index": "The measurement uses the command at that same sample."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized sampled plant obeys $p[k+1]=p[k]+v[k]+u[k]$, $v[k+1]=v[k]$, "
        f"with same-index sensor $y[k]=p[k]+2u[k]$. Commands are $u[0]={n}$, "
        f"$u[1]=0$ and measurements are $y[0]={2 * n + 1}$, $y[1]={2 * n + 1}$. Initialize "
        f"a plant-copy observer at $k=0$ to reproduce both measurements exactly under "
        f"these commands. Give its required initial velocity as one signed integer.",
        n,
    )


def solve_symbolic(n):
    p = 2 * n + 1 - 2 * n
    return 2 * n + 1 - p - n


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    def observations(state):
        p, v = state
        return np.array([p + 2 * n, p + v + n])

    base = observations((0, 0))
    obs = np.column_stack([observations(e) - base for e in np.eye(2)])
    x = np.linalg.solve(obs, np.full(2, 2 * n + 1) - base)
    assert numbers_match(x[1], round(x[1]), rtol=0, atol=1e-10)
    return round(x[1])
