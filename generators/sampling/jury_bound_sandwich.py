"""Largest stabilizing gain of a discrete loop by Jury's conditions, sandwiched context.

Conventions: config/conventions.md. Q3 style S (sandwich: unneeded context, data, context, ask).
"""

META = {
    "target_section": "q3",
    "topic": "Discrete-time closed-loop stability",
    "family": "jury-bound-sandwich",
    "axis_a": "A9",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e[k] = r[k] - y[k]",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A digital temperature loop for a reflow oven runs on a $32$-bit "
        r"processor with a $16$-bit ADC, and the heater uses solid-state relays; "
        r"none of these details enter the model below. The identified discrete "
        r"open-loop transfer function is $G(z)=\dfrac{K(z+0.2)}{(z-0.8)(z-0.5)}$, "
        r"closed with unity negative feedback and a gain $K>0$; the closed loop is "
        r"stable for small $K>0$. The same oven was previously run with a slower "
        r"sampling period, for which the identified model had poles at $0.64$ "
        r"and $0.25$ instead; that model is not the one asked about, and the "
        r"current loop meets the $\pm 1^\circ$C regulation requirement at its "
        r"operating gain. For the current model $G(z)$ above, find the supremum of "
        r"the gains $K$ for which the closed loop is stable. Give the exact value.",
        (0.2, 0.8, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    zero, p1, p2 = (sp.nsimplify(x) for x in params)
    z, k = sp.symbols("z k")
    char = sp.Poly(sp.expand((z - p1) * (z - p2) + k * (z + zero)), z)
    _, _, c0 = char.all_coeffs()
    limits = [*sp.solve(sp.Eq(c0, 1), k), *sp.solve(char.as_expr().subs(z, -1), k)]
    return min(x for x in limits if x > 0)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    zero, p1, p2 = params
    den = np.poly([p1, p2])

    def radius(k):
        return max(abs(np.roots(np.polyadd(den, k * np.array([1, zero]))))) - 1

    assert radius(0.05) < 0
    limit = brentq(radius, 0.05, 20, xtol=1e-14)
    assert radius(limit * 1.01) > 0
    assert numbers_match(radius(limit), 0.0, atol=1e-9, rtol=0)
    return round(limit, 9)
