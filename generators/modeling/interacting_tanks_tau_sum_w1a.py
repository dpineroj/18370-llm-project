"""Sum of time constants of two interacting tanks.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Fluid system modeling",
    "family": "interacting-tanks-time-constant-sum-w1a",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"normalized units": "unit areas and resistances"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Two interacting tanks with unit cross-sections obey $\dot h_1=q-(h_1-h_2)$ and "
        r"$\dot h_2=(h_1-h_2)-h_2$ in normalized units, where $q$ is the inflow to tank 1. "
        r"The model has two real negative poles $-1/\tau_1$ and $-1/\tau_2$. Give the exact "
        r"sum $\tau_1+\tau_2$ of the two time constants.",
        ((-1, 1), (1, -2)),
    )


def solve_symbolic(params):
    import sympy as sp

    (a, b), (c, d) = params
    s = sp.Symbol("s")
    poles = sp.solve((s - a) * (s - d) - b * c, s)
    return sp.nsimplify(sum(-1 / p for p in poles))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    (a, b), (c, d) = params
    eig = np.linalg.eigvals(np.array([[a, b], [c, d]], float))
    assert all(e.real < 0 and numbers_match(e.imag, 0.0, atol=1e-12, rtol=0) for e in eig)
    return float(sum(-1 / e.real for e in eig))
