"""True/false: Bode's gain-phase relation for minimum-phase systems.

Conventions: config/conventions.md.

For stable minimum-phase G, a constant magnitude slope of -20n dB/decade over a wide band implies
phase near -90 n degrees there. So -40 dB/decade gives about -180 degrees (true), and
-20 dB/decade does not give -180 degrees (false).
"""

META = {
    "target_section": "q2",
    "topic": "Bode gain-phase relation",
    "family": "bode-gain-phase-claim",
    "axis_a": "A6",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"minimum-phase": "minimum-phase"}

CLAIMS = (("40", "-40"), ("20", "-20"))


def render(seed):
    assert isinstance(seed, int)
    key, slope = CLAIMS[seed % 2]
    prompt = (
        "Claim: for a stable minimum-phase transfer function whose Bode magnitude falls at a "
        f"constant ${slope}$ dB/decade over several decades on both sides of a frequency "
        "$\\omega_{0}$, the phase at $\\omega_{0}$ is close to $-180^{\\circ}$. Is the claim true "
        "or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    n = 2 if key == "40" else 1
    w = sp.Symbol("omega", positive=True)
    # Model: n poles at 1e-3 and n zeros at 1e3 rad/s give slope -20n dB/dec on [1e-1, 1e1];
    # at w = 1 the phase is -n (atan(1000) - atan(1/1000)).
    phase = n * (sp.atan(w * 1000) * -1 + sp.atan(w / 1000)) * 180 / sp.pi
    val = float(phase.subs(w, 1))
    return abs(val + 180) < 5


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    n = 2 if key == "40" else 1
    w = np.geomspace(1e-1, 1e1, 201)
    g = ((1j * w / 1e3 + 1) / (1j * w / 1e-3 + 1)) ** n
    slope = np.diff(20 * np.log10(np.abs(g))) / np.diff(np.log10(w))
    assert numbers_match(float(np.mean(slope)), -20.0 * n, rtol=1e-3, atol=0)
    ph = np.degrees(np.angle(g[100])) if n == 1 else np.degrees(np.unwrap(np.angle(g)))[100]
    return bool(abs(ph + 180) < 5)
