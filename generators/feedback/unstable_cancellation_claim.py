"""True/false: does cancelling a plant pole with a controller zero give internal stability?

Conventions: config/conventions.md.

P(s) = b/((s - p)(s + c)), C(s) = k (s - p)/(s + a). T = PC/(1+PC) can have all poles in the open
left half-plane, but the input-disturbance map P/(1+PC) keeps the pole at s = p, so the loop is
not internally stable (false). Variant with a stable cancelled pole (s + p) is internally stable
(true).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Internal stability and cancellations",
    "family": "pole-zero-cancellation-internal-stability-claim",
    "axis_a": "A2",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"internally stable": "internally stable"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    unstable = seed % 2 == 0
    p, c, a, b, k = (rng.choice([1, 2, 3]), rng.choice([2, 4]), rng.choice([3, 5, 6]),
                     rng.choice([1, 2]), rng.choice([2, 4, 6]))
    sign = "-" if unstable else "+"
    prompt = (
        f"The plant $P(s)=\\dfrac{{{b}}}{{(s{sign}{p})(s+{c})}}$ is controlled by "
        f"$C(s)=\\dfrac{{{k}(s{sign}{p})}}{{s+{a}}}$ in unity negative feedback; the controller "
        f"zero exactly cancels the plant pole at $s={'' if unstable else '-'}{p}$, and "
        "$PC/(1+PC)$ has all its poles in the open left half-plane. Claim: this feedback loop is "
        "internally stable. Is the claim true or false? Answer true or false."
    )
    return prompt, (p, c, a, b, k, unstable)


def solve_symbolic(params):
    import sympy as sp

    p, c, a, b, k, unstable = params
    s = sp.Symbol("s")
    q = p if unstable else -p
    plant, ctrl = b / ((s - q) * (s + c)), k * (s - q) / (s + a)
    gang = [plant * ctrl / (1 + plant * ctrl), plant / (1 + plant * ctrl),
            ctrl / (1 + plant * ctrl), 1 / (1 + plant * ctrl)]
    ok = True
    for g in gang:
        _, den = sp.fraction(sp.cancel(g))
        ok &= all(sp.re(r) < 0 for r in sp.Poly(den, s).all_roots())
    return bool(ok)


def solve_numeric(params):
    import control as ct
    import numpy as np

    from verify._lib.loops import assert_internally_stable

    p, c, a, b, k, unstable = params
    q = p if unstable else -p
    plant = ct.ss(ct.tf([b], np.poly([q, -c])))
    ctrl = ct.ss(ct.tf([k, -k * q], [1.0, a]))
    try:
        assert_internally_stable(plant, ctrl)
    except AssertionError:
        return False
    return True
