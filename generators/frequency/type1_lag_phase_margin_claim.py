"""True/false claim about the phase margin of a type-1 loop with one or two lags.

Conventions: config/conventions.md.

Claim: "for every K > 0 the phase margin of L(s) = K/(s(s+a)...) is positive". With one lag the
phase never reaches -180 degrees, so the claim is true; with two lags the phase crosses -180
degrees and large K gives a negative margin, so it is false. Phase margin is pi + arg L(j w_gc).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Phase margin of type-1 loops",
    "family": "type1-lag-phase-margin-claim",
    "axis_a": "A6",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "phase margin": "phase margin",
}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    lags = 1 if seed % 2 == 0 else 2
    poles = sorted(rng.sample([1, 2, 3, 4, 5, 8, 10], lags))
    den = "s" + "".join(f"(s+{p})" for p in poles)
    prompt = (
        "Consider the loop transfer function "
        f"$L(s)=\\dfrac{{K}}{{{den}}}$ used in unity negative feedback, with gain $K>0$. "
        "Claim: for every $K>0$ the phase margin of this loop is positive. Is the claim true "
        "or false? Answer true or false."
    )
    return prompt, tuple(poles)


def solve_symbolic(poles):
    import sympy as sp

    w = sp.Symbol("w", positive=True)
    # Phase of L(jw) is -pi/2 - sum atan(w/p); it reaches -pi only if the sum can reach pi/2.
    total = sum(sp.atan(w / p) for p in poles)
    return bool(sp.limit(total, w, sp.oo) <= sp.pi / 2)


def solve_numeric(poles):
    import numpy as np

    from verify._lib.answer import numbers_match

    # Independent route: compute the phase margin directly for a sweep of gains.
    w = np.geomspace(1e-4, 1e5, 200001)
    resp = 1 / (1j * w * np.prod([1j * w + p for p in poles], axis=0))
    phase = np.unwrap(np.angle(resp))
    mags = np.abs(resp)
    margins = []
    for k in np.geomspace(1e-2, 1e6, 60):
        idx = int(np.argmin(np.abs(k * mags - 1)))
        margins.append(np.pi + phase[idx])
    assert numbers_match(float(phase[0]), -np.pi / 2, rtol=0, atol=1e-3)
    return bool(min(margins) > 0)
