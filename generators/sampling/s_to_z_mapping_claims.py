"""True/false claims on how z = e^{sT} maps s-plane loci into the z-plane.

Conventions: config/conventions.md.

A vertical line Re s = -sigma maps to the circle |z| = e^{-sigma T} (true). A constant-damping ray
s = w(-zeta + j sqrt(1 - zeta^2)) maps to a logarithmic spiral, not a circle (false).
"""

META = {
    "target_section": "q2",
    "topic": "s-plane to z-plane mapping",
    "family": "s-to-z-mapping-claims",
    "axis_a": "A9",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"z=e^{sT}": "z=e^{sT}"}

CLAIMS = (
    ("damping", "a ray of constant damping ratio $\\zeta$ (with $0<\\zeta<1$) in the s-plane "
                "maps to a circle centered at the origin of the z-plane"),
    ("sigma", "a vertical line $\\operatorname{Re}s=-\\sigma$ (with $\\sigma>0$) in the s-plane "
              "maps into a circle centered at the origin of the z-plane"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        f"Claim: under the mapping $z=e^{{sT}}$ with sampling period $T>0$, {text}. Is the claim "
        "true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    w, t = sp.symbols("omega T", positive=True)
    if key == "sigma":
        sigma = sp.Symbol("sigma", positive=True)
        mod = sp.Abs(sp.exp((-sigma + sp.I * w) * t))
        return bool(sp.simplify(sp.diff(sp.simplify(mod), w)) == 0)
    zeta = sp.Rational(1, 2)
    s = w * (-zeta + sp.I * sp.sqrt(1 - zeta**2))
    mod = sp.simplify(sp.Abs(sp.exp(s * t)))
    return bool(sp.simplify(sp.diff(mod, w)) == 0)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    w = np.linspace(0.1, 10, 200)
    s = -1.0 + 1j * w if key == "sigma" else w * (-0.5 + 1j * np.sqrt(0.75))
    mod = np.abs(np.exp(s * 0.1))
    assert numbers_match(float(np.isfinite(mod).all()), 1.0, rtol=0, atol=0)
    return bool(np.ptp(mod) < 1e-12)
