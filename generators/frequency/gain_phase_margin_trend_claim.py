"""True/false: how does the phase margin of K/(s(s+a)) change as K grows?

Conventions: config/conventions.md.

|L(j wc)| = 1 gives wc increasing in K, and the phase -90 - atan(wc/a) becomes more negative, so
the phase margin decreases (claim "increases" false, "decreases" true).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Phase margin versus loop gain",
    "family": "phase-margin-gain-trend-claim",
    "axis_a": "A6",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"phase margin": "phase margin"}


def render(seed):
    assert isinstance(seed, int)
    a = Random(seed).choice([1, 2, 5, 10])
    verb = "increases" if seed % 2 == 0 else "decreases"
    prompt = (
        f"Claim: for the loop $L(s)=\\dfrac{{K}}{{s(s+{a})}}$, increasing $K>0$ strictly {verb} "
        "the phase margin. Is the claim true or false? Answer true or false."
    )
    return prompt, (a, verb)


def solve_symbolic(params):
    import sympy as sp

    a, verb = params
    k, w = sp.symbols("K omega", positive=True)
    wc = sp.solve(sp.Eq(k**2, w**2 * (w**2 + a**2)), w)[0]
    pm = 90 - sp.atan(wc / a) * 180 / sp.pi
    dpm = sp.simplify(sp.diff(pm, k))
    decreasing = bool(sp.simplify(dpm.subs(k, 1)) < 0 and sp.simplify(dpm.subs(k, 100)) < 0)
    return decreasing if verb == "decreases" else not decreasing


def solve_numeric(params):
    import control as ct
    import numpy as np

    from verify._lib.answer import numbers_match

    a, verb = params
    pms = [ct.stability_margins(ct.tf([k], [1, a, 0]))[1] for k in np.geomspace(0.1, 1e3, 40)]
    diffs = np.diff(pms)
    assert numbers_match(float(np.isfinite(pms).all()), 1.0, rtol=0, atol=0)
    decreasing = bool(np.all(diffs < 0))
    return decreasing if verb == "decreases" else not decreasing
