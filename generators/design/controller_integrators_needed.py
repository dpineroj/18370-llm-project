"""Number of controller integrators needed when the plant has zeros at the origin.

Conventions: config/conventions.md.

Loop type = (controller integrators) - (plant zeros at s = 0). Zero step error needs type >= 1,
zero ramp error type >= 2, so the controller needs m + 1 or m + 2 integrators.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Integral action with plant zeros at the origin",
    "family": "controller-integrators-needed",
    "axis_a": "A8",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D1",
    "choices": ("0", "1", "2", "3"),
}
CONVENTIONS = {"zero steady-state error": "zero steady-state error"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    m, ramp = ((0, False), (0, True), (1, False))[seed % 3]
    num = "s" if m == 1 else "3"
    a, b = rng.sample([1, 2, 4], 2)
    ref = "unit ramp $r(t)=t$" if ramp else "unit step"
    note = " has a zero at the origin" if m == 1 else " has no zeros"
    prompt = (
        f"The plant $P(s)=\\dfrac{{{num}}}{{(s+{a})(s+{b})}}${note}. What is the smallest number "
        "of integrators (poles at $s=0$) that a controller $C(s)$ must contain so that the "
        f"unity-feedback loop, if stable, tracks a {ref} with zero steady-state error? Answer "
        "with exactly one of: 0, 1, 2, 3."
    )
    return prompt, (m, ramp, a, b)


def solve_symbolic(params):
    import sympy as sp

    m, ramp, a, b = params
    s, k = sp.symbols("s k", positive=True)
    plant = (s if m else 3) / ((s + a) * (s + b))
    r = 1 / s**2 if ramp else 1 / s
    for n in range(4):
        loop = k / s**n * plant
        e = sp.limit(s * r / (1 + loop), s, 0)
        if e == 0:
            return str(n)
    raise AssertionError("more than three integrators")


def solve_numeric(params):

    from verify._lib.answer import numbers_match

    m, ramp, a, b = params
    # Evaluate the steady-state error expression s R(s)/(1 + L(s)) at a tiny s.
    for n in range(4):
        errs = []
        for sv in (1e-4, 1e-5):
            loop = 1.0 / sv**n * (sv if m else 3.0) / ((sv + a) * (sv + b))
            errs.append(abs(sv * (1 / sv**2 if ramp else 1 / sv) / (1 + loop)))
        if errs[1] < 0.5 * errs[0] and errs[1] < 1e-3:
            assert numbers_match(float(n >= m), 1.0, rtol=0, atol=0)
            return str(n)
    raise AssertionError("more than three integrators")
