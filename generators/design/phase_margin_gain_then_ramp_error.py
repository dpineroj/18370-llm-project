"""Choose K for a target phase margin, then give the ramp-tracking error.

Conventions: config/conventions.md.

L = K/(s(s + a)): phase -90 - atan(w/a) = -180 + PM gives w_c = a tan(90 - PM),
K = w_c sqrt(w_c^2 + a^2), and the unit-ramp error is 1/K_v = a/K.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Phase-margin design and ramp error",
    "family": "phase-margin-gain-then-ramp-error",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"phase margin": "phase margin"}

CASES = [(1, 45), (1, 60), (2, 45), (3, 60), (2, 30)]


def render(seed):
    assert isinstance(seed, int)
    a, pm = CASES[Random(seed).randrange(len(CASES))]
    loop = "\\dfrac{K}{s(s+1)}" if a == 1 else f"\\dfrac{{K}}{{s(s+{a})}}"
    prompt = (
        f"For the unity negative-feedback loop with $L(s)={loop}$, $K>0$, choose $K$ so that "
        f"the phase margin is exactly ${pm}^{{\\circ}}$. With that $K$, what is the "
        "steady-state error $e=r-y$ to the unit ramp reference $r(t)=t$? Give the exact value."
    )
    return prompt, (a, pm)


def solve_symbolic(params):
    import sympy as sp

    a, pm = params
    w = sp.Symbol("omega", positive=True)
    wc = sp.solve(sp.Eq(sp.atan(w / a), sp.pi / 2 - sp.pi * pm / 180), w)[0]
    k = sp.simplify(wc * sp.sqrt(wc**2 + a**2))
    s = sp.Symbol("s")
    kv = sp.limit(s * k / (s * (s + a)), s, 0)
    return sp.nsimplify(sp.simplify(1 / kv))


def solve_numeric(params):
    import control as ct
    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, pm = params

    def margin(k):
        return ct.stability_margins(ct.tf([k], [1, a, 0]))[1] - pm

    k = brentq(margin, 1e-3, 1e3, xtol=1e-13)
    t = np.linspace(0, 200, 200001)
    cl = ct.feedback(ct.tf([k], [1, a, 0]), 1)
    _, y = ct.forced_response(cl, T=t, U=t)
    err = t[-1] - y[-1]
    assert numbers_match(err, a / k, rtol=1e-5, atol=0)
    exact = {(1, 45): 1 / sp.sqrt(2), (1, 60): sp.Rational(3, 2),
             (2, 45): sp.sqrt(2) / 4, (3, 60): sp.Rational(1, 2), (2, 30): sp.sqrt(3) / 12}
    value = exact[(a, pm)]
    assert numbers_match(float(value), a / k, rtol=1e-9, atol=0)
    return value
