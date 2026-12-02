"""Passive lead or lag RC network transfer function, symbolic in R1, R2 and C.

Conventions: config/conventions.md.

Lead: (R1 || C) in series, R2 to ground: Vo/Vi = R2 (R1 C s + 1)/(R1 R2 C s + R1 + R2).
Lag: R1 in series, R2 + C in series to ground: Vo/Vi = (R2 C s + 1)/((R1 + R2) C s + 1).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Passive compensator networks",
    "family": "passive-lead-lag-network-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"no load": "no load"}


def render(seed):
    assert isinstance(seed, int)
    lag = Random(seed).randrange(2) == 1
    if lag:
        desc = ("a resistor $R_{1}$ connects the input node to the output node, and a resistor "
                "$R_{2}$ in series with a capacitor $C$ connects the output node to ground")
    else:
        desc = ("a resistor $R_{1}$ in parallel with a capacitor $C$ connects the input node to "
                "the output node, and a resistor $R_{2}$ connects the output node to ground")
    prompt = (
        f"In a passive network, {desc}. With no load on the output, give $V_{{o}}(s)/V_{{i}}(s)$ "
        "as a simplified rational expression in $s$, $R_{1}$, $R_{2}$ and $C$."
    )
    return prompt, lag


def solve_symbolic(lag):
    import sympy as sp

    s, r1, r2, c = sp.symbols("s R_1 R_2 C", positive=True)
    zc = 1 / (c * s)
    if lag:
        top, bottom = r1, r2 + zc
    else:
        top, bottom = r1 * zc / (r1 + zc), r2
    return sp.factor(sp.simplify(bottom / (top + bottom)))


def solve_numeric(lag):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, r1, r2, c = sp.symbols("s R_1 R_2 C", positive=True)
    expr = ((r2 * c * s + 1) / ((r1 + r2) * c * s + 1) if lag
            else r2 * (r1 * c * s + 1) / (r1 * r2 * c * s + r1 + r2))
    for r1v, r2v, cv, sv in ((1e3, 2e3, 1e-6, 500j), (3.0, 0.5, 0.2, 1.0 + 2.0j)):
        # Nodal analysis at the output node: (vi - vo) Y_top = vo Y_bottom.
        y_top = 1 / r1v if lag else 1 / r1v + cv * sv
        y_bot = 1 / (r2v + 1 / (cv * sv)) if lag else 1 / r2v
        vo = np.linalg.solve(np.array([[y_top + y_bot]]), np.array([y_top]))[0]
        got = complex(expr.subs({s: sv, r1: r1v, r2: r2v, c: cv}))
        assert numbers_match(abs(got - vo), 0.0, rtol=0, atol=1e-12)
    return sp.factor(expr)
