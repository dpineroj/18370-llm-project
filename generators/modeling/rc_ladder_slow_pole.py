"""Slower pole of an unloaded two-section RC ladder.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Electrical circuit modeling",
    "family": "rc-ladder-slow-pole",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"normalized": "R = C = 1 so time is in units of RC"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An input voltage $u$ drives a resistor $R$ into node 1, which has "
        r"capacitor $C$ to ground; "
        r"node 1 connects through a second resistor $R$ to node 2, which has a "
        r"second capacitor $C$ "
        r"to ground, and the output is the node 2 voltage with no load. In normalized units "
        r"$R=C=1$. Give the exact slower (closer to zero) pole of the transfer function from $u$ "
        r"to the output.",
        (1, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    r, c = params
    s, v1, v2, u = sp.symbols("s v1 v2 u")
    eqs = [c * s * v1 - (u - v1) / r + (v1 - v2) / r, c * s * v2 - (v1 - v2) / r]
    sol = sp.solve(eqs, [v1, v2], dict=True)[0]
    den = sp.denom(sp.together(sol[v2] / u))
    return max(sp.solve(den, s), key=lambda x: float(x))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    r, c = params
    a = np.array([[-2 / (r * c), 1 / (r * c)], [1 / (r * c), -1 / (r * c)]])
    eig = np.sort(np.linalg.eigvals(a).real)
    assert numbers_match(eig.sum(), -3.0, atol=1e-12, rtol=0)
    return eig[-1]
