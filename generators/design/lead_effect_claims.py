"""True/false claims about the frequency response of a lead compensator (s+z)/(s+p), 0 < z < p.

Conventions: config/conventions.md.

|C(j inf)|/|C(0)| = p/z > 1, so a lead raises high-frequency gain (true). Its phase
atan(w/z) - atan(w/p) is positive for every w > 0, so "adds phase lag" is false.
"""

META = {
    "target_section": "q2",
    "topic": "Lead compensator frequency response",
    "family": "lead-compensator-effect-claims",
    "axis_a": "A8",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"0<z<p": "0<z<p"}

CLAIMS = (
    ("hf_gain", "inserting it in a loop raises the loop's high-frequency gain relative to its "
                "low-frequency gain, which tends to amplify sensor noise"),
    ("lag", "it contributes phase lag (negative phase) at every frequency $\\omega>0$, which is "
            "why it is placed below the gain-crossover frequency"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        "Consider the lead compensator $C(s)=\\dfrac{s+z}{s+p}$ with $0<z<p$. "
        f"Claim: {text}. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s, w = sp.symbols("s omega", positive=True)
    z, p = sp.symbols("z p", positive=True)
    c = (s + z) / (s + p)
    ratio = sp.limit(c, s, sp.oo) / c.subs(s, 0)
    if key == "hf_gain":
        return bool(sp.simplify(ratio - p / z) == 0 and (p / z).subs(p, z + 1) > 1)
    phase = sp.atan(w / z) - sp.atan(w / p)
    # d/dw of the phase at small w is 1/z - 1/p > 0 when z < p, and the phase is never negative.
    slope0 = sp.diff(phase, w).subs(w, 0)
    return bool(sp.simplify(slope0.subs(p, 2 * z)) < 0)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    w = np.geomspace(1e-3, 1e3, 2001)
    for z, p in ((1.0, 10.0), (0.5, 2.0)):
        c = (1j * w + z) / (1j * w + p)
        assert numbers_match(abs(c[-1]) / abs(c[0]), p / z, rtol=1e-2, atol=0)
        if key == "lag":
            return bool(np.all(np.angle(c) < 0))
    return True
