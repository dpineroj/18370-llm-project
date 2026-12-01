"""True/false: can proportional gain alone remove step error (type-0 vs type-1 plant)?

Conventions: config/conventions.md.

Type 0: e_ss = 1/(1 + kp P(0)) > 0 for every finite kp (claim of exact zero is false).
Type 1: e_ss = 0 for every stabilizing kp > 0 (true).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Proportional control and step error",
    "family": "p-gain-step-error-claim",
    "axis_a": "A8",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"proportional gain": "proportional gain"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    k = rng.choice([2, 3, 5])
    a, b = rng.sample([1, 2, 3, 4], 2)
    type1 = seed % 2 == 1
    if type1:
        plant, kind = f"\\dfrac{{{k}}}{{s(s+{a})}}", "type-1"
        text = "every proportional gain $k_{p}>0$ that keeps the loop stable makes"
    else:
        plant, kind = f"\\dfrac{{{k}}}{{(s+{a})(s+{b})}}", "type-0"
        text = ("a sufficiently large finite proportional gain $k_{p}$ (keeping the loop stable) "
                "makes")
    prompt = (
        f"Claim: in a unity-feedback loop around the {kind} plant $P(s)={plant}$, {text} the "
        "steady-state error to a unit step exactly zero. Is the claim true or false? Answer true "
        "or false."
    )
    return prompt, (k, a, b, type1)


def solve_symbolic(params):
    import sympy as sp

    k, a, b, type1 = params
    s, kp = sp.symbols("s k_p", positive=True)
    plant = k / (s * (s + a)) if type1 else k / ((s + a) * (s + b))
    err = sp.limit(1 / (1 + kp * plant), s, 0)
    return bool(sp.simplify(err) == 0)


def solve_numeric(params):
    import control as ct
    import numpy as np

    from verify._lib.answer import numbers_match

    k, a, b, type1 = params
    plant = ct.tf([k], [1, a, 0] if type1 else np.poly([-a, -b]))
    errs = []
    for kp in (1.0, 10.0, 100.0):
        loop = ct.feedback(kp * plant, 1)
        assert numbers_match(float(max(loop.poles().real) < 0), 1.0, rtol=0, atol=0)
        errs.append(1 - float(ct.dcgain(loop)))
    return bool(max(abs(e) for e in errs) < 1e-12)
