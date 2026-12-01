"""Unbuffered RC ladder (two or three identical sections), symbolic in R and C.

Conventions: config/conventions.md.

Loading makes the two-section ladder 1/(R^2C^2 s^2 + 3RCs + 1), not 1/(RCs + 1)^2; three
sections give 1/(R^3C^3 s^3 + 5R^2C^2 s^2 + 6RCs + 1).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Loaded RC ladder networks",
    "family": "rc-ladder-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"no buffer": "no buffer"}


def render(seed):
    assert isinstance(seed, int)
    n = Random(seed).choice([2, 3])
    word = {2: "Two", 3: "Three"}[n]
    which = {2: "second", 3: "third"}[n]
    prompt = (
        f"{word} identical RC sections (each a series resistor $R$ followed by a capacitor $C$ "
        "to ground) are cascaded with no buffer between them, so each section loads the one "
        f"before it. The output is the voltage across the {which} capacitor, with no external "
        "load. Give $V_{o}(s)/V_{i}(s)$ as a simplified rational expression in $s$, $R$ and $C$."
    )
    return prompt, n


def solve_symbolic(n):
    import sympy as sp

    s, r, c = sp.symbols("s R C", positive=True)
    vi = sp.Symbol("V_i")
    v = sp.symbols(f"v1:{n + 1}")
    eqs = []
    for i in range(n):
        left = vi if i == 0 else v[i - 1]
        right = (v[i + 1] - v[i]) / r if i + 1 < n else 0
        eqs.append(sp.Eq((left - v[i]) / r + right, c * s * v[i]))
    sol = sp.solve(eqs, v, dict=True)[0]
    return sp.factor(sp.simplify(sol[v[-1]] / vi))


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, r, c = sp.symbols("s R C", positive=True)
    tau = r * c * s
    expr = (1 / (tau**2 + 3 * tau + 1) if n == 2
            else 1 / (tau**3 + 5 * tau**2 + 6 * tau + 1))
    for rv, cv, sv in ((1e3, 1e-6, 300j), (2.0, 0.5, 0.4 + 1.1j)):
        # ABCD chain: series R then shunt C, repeated; open-circuit output gives 1/A.
        total = np.eye(2, dtype=complex)
        for _ in range(n):
            total = total @ np.array([[1, rv], [0, 1]]) @ np.array([[1, 0], [cv * sv, 1]])
        got = complex(expr.subs({s: sv, r: rv, c: cv}))
        assert numbers_match(abs(got - 1 / total[0, 0]), 0.0, rtol=0, atol=1e-12)
    return sp.factor(expr)
