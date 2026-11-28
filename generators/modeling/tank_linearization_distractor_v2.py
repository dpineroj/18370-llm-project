"""Equilibrium input and linearized pole of a draining tank, with distractor context (v2).

Replaces modeling.tank_linearization_distractor (q3 d067, rejected: a 2 m tank height read
as contradicting the normalized equilibrium level h = 4).

Conventions: config/conventions.md. Pilot style D (distractor preamble, decisive data mid-question).
"""

META = {
    "target_section": "q3",
    "topic": "Linearization about an equilibrium",
    "family": "tank-linearization-distractor-v2",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "already includes": "the given equation already contains the tank geometry",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A municipal water tank is monitored by a level sensor with $1$ mm "
        r"resolution that reports every $2$ s, its inlet valve has a $2$ s stroke "
        r"time, and the site logs show the pump was replaced last year. In "
        r"dimensionless units (level and time both normalized, with all tank "
        r"constants absorbed so the equation already includes them) the level "
        r"obeys "
        r"$\dot h=-2\sqrt{h}+u$ with $h>0$. The tank is to be held at the "
        r"equilibrium level $h=4$. Report the ordered pair $(a,b)$ where $a$ is "
        r"the constant inflow $u$ that holds this equilibrium and $b$ is the pole "
        r"of the linearized model $\delta\dot h=b\,\delta h+\delta u$ about it. "
        r"Give exact values.",
        (2, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    c, h0 = params
    h = sp.Symbol("h", positive=True)
    flow = c * sp.sqrt(h)
    return sp.Tuple(flow.subs(h, h0), -sp.diff(flow, h).subs(h, h0))


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    c, h0 = params
    u0 = c * h0**0.5
    # Independent route: central finite difference of the vector field at equilibrium.
    eps = 1e-6
    slope = ((-c * (h0 + eps) ** 0.5 + u0) - (-c * (h0 - eps) ** 0.5 + u0)) / (2 * eps)
    assert numbers_match(-c * h0**0.5 + u0, 0.0, atol=1e-12, rtol=0)
    return (u0, round(slope, 8))
