"""True/false: does a discretization rule map every stable continuous system to a stable one?

Conventions: config/conventions.md.

Forward Euler s = (z - 1)/T maps s = -a to z = 1 - aT, outside the unit circle when aT > 2, so
it does not preserve stability for every T (false). Backward Euler s = (z - 1)/(T z) maps the
open left half-plane into the disk |z - 1/2| < 1/2 (true). Tustin s = (2/T)(z - 1)/(z + 1) maps
it onto the open unit disk (true).
"""

META = {
    "target_section": "q2",
    "topic": "Stability of discretization rules",
    "family": "discretization-stability-claims",
    "axis_a": "A9",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"for every sampling period $T>0$": "for every sampling period $T>0$"}

RULES = (
    ("forward", "forward-Euler substitution $s=\\dfrac{z-1}{T}$"),
    ("backward", "backward-Euler substitution $s=\\dfrac{z-1}{Tz}$"),
    ("tustin", "Tustin (bilinear) substitution $s=\\dfrac{2}{T}\\dfrac{z-1}{z+1}$"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = RULES[seed % len(RULES)]
    prompt = (
        "Claim: discretizing any stable continuous-time rational transfer function (all poles "
        f"with negative real part) with the {text} gives a stable discrete-time transfer "
        "function (all poles strictly inside the unit circle) for every sampling period $T>0$. "
        "Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    t = sp.Symbol("T", positive=True)
    x = sp.Symbol("x", negative=True)
    y = sp.Symbol("y", real=True)
    s = x + sp.I * y
    if key == "forward":
        # z = 1 + sT; the stable pole s = -3/T maps to z = -2, outside the unit circle.
        return not bool(sp.Abs((1 + s * t).subs({x: -3 / t, y: 0})) > 1)
    if key == "backward":
        # |z| < 1 iff |1 - sT|^2 - 1 > 0; that difference is -2xT + (x^2 + y^2)T^2.
        diff = sp.expand(sp.Abs(1 - s * t) ** 2 - 1)
        return bool(diff.is_positive)
    # Tustin: |1 + u|^2 - |1 - u|^2 = 4 Re(u) with u = sT/2, negative for x < 0.
    u = s * t / 2
    diff = sp.expand(sp.Abs(1 + u) ** 2 - sp.Abs(1 - u) ** 2)
    return bool(diff.is_negative)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    rng = np.random.default_rng(1)
    pts = -rng.uniform(1e-3, 50, 20000) + 1j * rng.uniform(-50, 50, 20000)
    worst = 0.0
    for tv in (0.01, 0.1, 1.0, 10.0):
        z = {"forward": 1 + pts * tv, "backward": 1 / (1 - pts * tv),
             "tustin": (1 + pts * tv / 2) / (1 - pts * tv / 2)}[key]
        worst = max(worst, float(np.max(np.abs(z))))
    # Either clearly outside (a counterexample) or every sampled image strictly inside.
    assert worst > 1.01 or numbers_match(float(worst < 1), 1.0, rtol=0, atol=0)
    return bool(worst < 1)
