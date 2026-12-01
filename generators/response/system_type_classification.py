"""Read the system type of a unity-feedback loop, including an origin zero that cancels a pole.

Conventions: config/conventions.md.

Type = (poles of L at s = 0) - (zeros of L at s = 0) after cancellation. Seeds put a factor s in
the numerator half the time, so the visible power of s in the denominator overstates the type.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "System type",
    "family": "loop-system-type-classification",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D1",
    "choices": ("0", "1", "2", "3"),
}
CONVENTIONS = {"system type": "system type"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    zero_at_origin = seed % 2 == 0
    n = rng.choice([1, 2, 3]) if zero_at_origin else rng.choice([0, 1, 2, 3])
    k = rng.choice([2, 4, 5, 10])
    z, p = rng.sample([1, 2, 3, 6], 2)
    num = f"{k}{'s' if zero_at_origin else ''}(s+{z})"
    spow = {0: "", 1: "s", 2: "s^{2}", 3: "s^{3}"}[n]
    prompt = (
        f"What is the system type of the unity-feedback loop with "
        f"$L(s)=\\dfrac{{{num}}}{{{spow}(s+{p})}}$? Answer with exactly one of: 0, 1, 2, 3."
    )
    return prompt, (k, z, p, n, zero_at_origin)


def solve_symbolic(params):
    import sympy as sp

    k, z, p, n, zo = params
    s = sp.Symbol("s")
    loop = sp.cancel(k * s ** int(zo) * (s + z) / (s**n * (s + p)))
    _, den = sp.fraction(loop)
    return str(sp.Poly(den, s).monoms()[-1][0] if den.subs(s, 0) == 0 else 0)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    k, z, p, n, zo = params
    w = np.array([1e-6, 1e-5])
    s = 1j * w
    mag = np.abs(k * s ** int(zo) * (s + z) / (s**n * (s + p)))
    slope = np.log10(mag[1] / mag[0])  # -type per decade at low frequency
    kind = int(round(-slope))
    assert numbers_match(-slope, float(kind), rtol=0, atol=1e-3)
    return str(kind)
