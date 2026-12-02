"""Identify K/(tau s + 1) from its DC gain and the phase at one frequency.

Conventions: config/conventions.md.

DC gain K. Phase -atan(w tau) = -phi gives tau = tan(phi)/w; phi = 45 deg gives tau = 1/w,
phi = 60 deg gives tau = sqrt(3)/w.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Identification from frequency response",
    "family": "identify-first-order-from-phase",
    "axis_a": "A6",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"DC gain": "DC gain"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    k, w, phi = rng.choice([2, 3, 5]), rng.choice([1, 2, 4]), rng.choice([45, 60])
    prompt = (
        "A plant is known to have the form $G(s)=\\dfrac{K}{\\tau s+1}$ with $K>0$ and "
        f"$\\tau>0$. Measurements give a DC gain of ${k}$ and a phase of $-{phi}^{{\\circ}}$ at "
        f"$\\omega={w}$ rad/s. Give $G(s)$ as an expression in $s$."
    )
    return prompt, (k, w, phi)


def solve_symbolic(params):
    import sympy as sp

    k, w, phi = params
    s = sp.Symbol("s")
    tau = sp.Symbol("tau", positive=True)
    tv = sp.solve(sp.Eq(sp.atan(w * tau), sp.pi * phi / 180), tau)[0]
    return sp.simplify(k / (tv * s + 1))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    k, w, phi = params
    s = sp.Symbol("s")
    tv = brentq(lambda t: -np.degrees(np.arctan(w * t)) + phi, 1e-9, 1e3)
    exact = sp.tan(sp.pi * phi / 180) / w
    assert numbers_match(tv, float(exact), rtol=1e-10, atol=0)
    g = k / (1j * w * tv + 1)
    assert numbers_match(float(np.degrees(np.angle(g))), -float(phi), rtol=1e-9, atol=0)
    return sp.simplify(k / (exact * s + 1))
