"""Lumped thermal model: temperature rise (or heat outflow) over heating power, symbolic.

Conventions: config/conventions.md.

C theta' = q - theta/R: Theta/Q = R/(R C s + 1). Heat outflow q_out = theta/R:
Q_out/Q = 1/(R C s + 1).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Thermal system models",
    "family": "thermal-rc-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"thermal resistance": "thermal resistance"}


def render(seed):
    assert isinstance(seed, int)
    outflow = Random(seed).randrange(2) == 1
    ask = ("the heat flow $q_{o}(t)$ from the body to the surroundings as output, give "
           "$Q_{o}(s)/Q(s)$" if outflow else "$\\theta(t)$ as output, give $\\Theta(s)/Q(s)$")
    prompt = (
        "A body with thermal capacitance $C$ is heated with power $q(t)$ and loses heat to "
        "ambient through a thermal resistance $R$; let $\\theta(t)$ be its temperature above "
        f"ambient, initially zero. Taking {ask} as an expression in $s$, $R$ and $C$."
    )
    return prompt, outflow


def solve_symbolic(outflow):
    import sympy as sp

    s, r, c = sp.symbols("s R C", positive=True)
    th, q = sp.symbols("Theta Q")
    sol = sp.solve(sp.Eq(c * s * th, q - th / r), th)[0]
    out = sol / r if outflow else sol
    return sp.factor(sp.simplify(out / q))


def solve_numeric(outflow):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    s, r, c = sp.symbols("s R C", positive=True)
    expr = 1 / (r * c * s + 1) if outflow else r / (r * c * s + 1)
    rv, cv = 2.0, 3.0
    sol = solve_ivp(lambda _t, x: [(1.0 - x[0] / rv) / cv], (0, 10), [0.0], dense_output=True,
                    rtol=1e-11, atol=1e-13)
    th = sol.sol(10.0)[0]
    out = th / rv if outflow else th
    # Step response of the claimed G at t = 10: G(0) (1 - e^{-t/(RC)}).
    pred = float(expr.subs({s: 0, r: rv, c: cv})) * (1 - np.exp(-10 / (rv * cv)))
    assert numbers_match(out, pred, rtol=1e-8, atol=0)
    return sp.factor(expr)
