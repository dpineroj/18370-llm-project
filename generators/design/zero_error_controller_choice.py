"""Simplest controller (P, PD or PI) giving zero steady-state step error for a given plant.

Conventions: config/conventions.md.

Zero step error in unity feedback needs a free integrator in the loop. A type-1 plant already has
one, so P suffices; a type-0 plant needs PI (PD adds no integrator).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Controller structure for steady-state error",
    "family": "zero-step-error-controller-choice",
    "axis_a": "A8",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
    "choices": ("P", "PD", "PI"),
}
CONVENTIONS = {"steady-state error": "steady-state error"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    integ = seed % 2 == 0
    k = rng.choice([2, 3, 5])
    a, b = rng.sample([1, 2, 4, 6], 2)
    den = f"s(s+{a})" if integ else f"(s+{a})(s+{b})"
    prompt = (
        f"The plant $P(s)=\\dfrac{{{k}}}{{{den}}}$ is in a unity negative-feedback loop. Which "
        "of the following is the simplest controller that gives zero steady-state error to a "
        "unit step reference, assuming its gains are chosen so that the loop is stable? Answer "
        "with exactly one of: P, PD, PI."
    )
    return prompt, (k, a, b, integ)


def solve_symbolic(params):
    import sympy as sp

    k, a, b, integ = params
    s, kp, ki = sp.symbols("s k_p k_i", positive=True)
    plant = k / (s * (s + a)) if integ else k / ((s + a) * (s + b))
    for name, ctrl in (("P", kp), ("PI", kp + ki / s)):
        err = sp.limit(s * (1 / s) / (1 + ctrl * plant), s, 0)
        if err == 0:
            return name
    raise AssertionError("no controller gives zero error")


def solve_numeric(params):
    import control as ct
    import numpy as np

    from verify._lib.answer import numbers_match

    k, a, b, integ = params
    plant = ct.tf([k], [1, a, 0] if integ else np.poly([-a, -b]))
    t = np.linspace(0, 400, 40001)
    for name, ctrl in (("P", ct.tf([2.0], [1])), ("PI", ct.tf([2.0, 2.0], [1, 0]))):
        loop = ct.feedback(ctrl * plant, 1)
        assert numbers_match(float(max(loop.poles().real) < 0), 1.0, rtol=0, atol=0)
        y = ct.step_response(loop, t).outputs
        if abs(1 - y[-1]) < 1e-6:
            return name
    raise AssertionError("no controller gives zero error")
