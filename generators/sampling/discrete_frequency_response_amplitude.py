"""Steady-state amplitude of a first-order discrete system driven by a sampled cosine.

Conventions: config/conventions.md.

H(z) = (1 - p)/(z - p) (unit DC gain) or b/(z - p); input cos(Omega k): amplitude |H(e^{j Omega})|.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Discrete-time frequency response",
    "family": "discrete-frequency-response-amplitude",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {"steady-state output": "steady-state output"}

FREQS = (("\\pi k/2", 2), ("\\pi k/3", 3), ("\\pi k/4", 4), ("2\\pi k/3", 1.5))


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def render(seed):
    assert isinstance(seed, int)
    import math

    rng = Random(seed)
    while True:
        p = rng.choice([0.5, 0.8, -0.5, 0.3])
        b = rng.choice([0.5, 1, 2])
        text, div = FREQS[rng.randrange(len(FREQS))]
        w = math.pi / div
        if _rounding_safe(abs(b) / math.hypot(math.cos(w) - p, math.sin(w))):
            break
    prompt = (
        f"The stable discrete-time system $H(z)=\\dfrac{{{b:g}}}{{z{'-' if p > 0 else '+'}"
        f"{abs(p):g}}}$ is driven by $u[k]=\\cos({text})$ for $k\\geq0$. What is the amplitude "
        "of the steady-state output sinusoid? Give 4 significant figures."
    )
    return prompt, (p, b, div)


def solve_symbolic(params):
    import sympy as sp

    p, b, div = (sp.nsimplify(v) for v in params)
    # |b/(e^{j W} - p)| = |b| / sqrt((cos W - p)^2 + sin^2 W).
    w = sp.pi / div
    return sp.N(sp.Abs(b) / sp.sqrt((sp.cos(w) - p) ** 2 + sp.sin(w) ** 2), 30)


def solve_numeric(params):
    import numpy as np
    from scipy.signal import lfilter

    from verify._lib.answer import numbers_match

    p, b, div = params
    k = np.arange(4000)
    u = np.cos(np.pi * k / div)
    y = lfilter([0.0, b], [1.0, -p], u)
    exact = abs(b / (np.exp(1j * np.pi / div) - p))
    # Project the steady-state tail onto cos/sin over a whole number of periods (2400 samples
    # is a multiple of every period used: 3, 4, 6, 8).
    tail = slice(1600, 4000)
    c = 2 * np.mean(y[tail] * np.cos(np.pi * k[tail] / div))
    s_ = 2 * np.mean(y[tail] * np.sin(np.pi * k[tail] / div))
    proj = float(np.hypot(c, s_))
    assert numbers_match(proj, exact, rtol=1e-6, atol=0)
    return proj
