"""Smallest integrator gain meeting a sensitivity specification.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Sensitivity specification",
    "family": "integrator-sensitivity-spec-w1c",
    "axis_a": "A10",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "sensitivity": "S = 1/(1+L)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A loop $L(s)=K/s$ with $K>0$ must satisfy the sensitivity specification "
        r"$|S(j1)|\leq 0.1$ at $1$ rad/s, where $S=1/(1+L)$. Give the smallest admissible $K$ "
        r"exactly.",
        (1, 0.1),
    )


def solve_symbolic(params):
    import sympy as sp

    w, bound = params
    k = sp.Symbol("k", positive=True)
    return sp.solve(sp.Eq(w**2 / (w**2 + k**2), sp.nsimplify(bound) ** 2), k)[0]


def solve_numeric(params):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    w, bound = params

    def gap(k):
        return abs(1 / (1 + k / (1j * w))) - bound

    k = brentq(gap, 0.1, 1e3, xtol=1e-15)
    assert numbers_match(gap(k), 0.0, atol=1e-12, rtol=0)
    return k
