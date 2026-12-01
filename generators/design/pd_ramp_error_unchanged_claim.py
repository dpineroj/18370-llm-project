"""True/false: does adding D (or I) action change the ramp error of a type-1 loop?

Conventions: config/conventions.md.

P = k/(s(s+a)). With C = kp: e_ramp = a/(k kp). C = kp + kd s keeps Kv = kp k/a (unchanged,
true). C = kp + ki/s makes the loop type 2, so the ramp error becomes 0 (changed, false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Derivative and integral action versus ramp error",
    "family": "pd-pi-ramp-error-claim",
    "axis_a": "A8",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unit ramp": "unit ramp"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    k, a = rng.choice([2, 4, 6]), rng.choice([1, 2, 3])
    pd = seed % 2 == 0
    new = "k_{p}+k_{d}s" if pd else "k_{p}+\\dfrac{k_{i}}{s}"
    extra = "k_{d}>0" if pd else "k_{i}>0"
    prompt = (
        f"Claim: replacing the proportional controller $C(s)=k_{{p}}$ by $C(s)={new}$ (same "
        f"$k_{{p}}>0$, with ${extra}$) in a stable unity-feedback loop around "
        f"$P(s)=\\dfrac{{{k}}}{{s(s+{a})}}$ leaves the steady-state error to a unit ramp "
        "unchanged, provided the loop remains stable. Is the claim true or false? Answer true or "
        "false."
    )
    return prompt, (k, a, pd)


def solve_symbolic(params):
    import sympy as sp

    k, a, pd = params
    s, kp, k2 = sp.symbols("s k_p k_2", positive=True)
    plant = k / (s * (s + a))
    base = sp.limit(s * plant * kp, s, 0)
    new = sp.limit(s * plant * ((kp + k2 * s) if pd else (kp + k2 / s)), s, 0)
    return bool(sp.simplify(new - base) == 0)


def solve_numeric(params):
    import control as ct
    import numpy as np

    from verify._lib.answer import numbers_match

    k, a, pd = params
    plant = ct.tf([k], [1, a, 0])
    t = np.linspace(0, 200, 20001)
    errs = []
    for ctrl in (ct.tf([1.0], [1]), ct.tf([0.5, 1.0], [1]) if pd else ct.tf([1.0, 0.2], [1, 0])):
        loop = ct.feedback(ctrl * plant, 1)
        assert numbers_match(float(max(loop.poles().real) < 0), 1.0, rtol=0, atol=0)
        y = ct.forced_response(loop, t, t).outputs
        errs.append(t[-1] - y[-1])
    return bool(abs(errs[0] - errs[1]) < 1e-4)
