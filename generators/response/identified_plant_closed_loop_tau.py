"""Identify a first-order plant from its step response, close a unity loop, give the tau.

Conventions: config/conventions.md.

y = K (1 - e^{-a t}) gives G = K a/(s + a). Unity feedback: K a/(s + a + K a), so the closed-loop
time constant is 1/(a (1 + K)).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Identification then feedback",
    "family": "identified-plant-closed-loop-tau",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"time constant": "time constant"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    k, a = rng.choice([1, 2, 3]), rng.choice([1, 2, 4, 5])
    gain = "" if k == 1 else str(k)
    expo = "e^{-t}" if a == 1 else f"e^{{-{a}t}}"
    prompt = (
        "A stable first-order plant, initially at rest, has unit step response "
        f"$y(t)={gain}(1-{expo})$ for $t\\geq0$. The plant is then placed in a unity "
        "negative-feedback loop with no controller (controller gain 1). What is the time "
        "constant of the closed loop, in seconds? Give the exact value."
    )
    return prompt, (k, a)


def solve_symbolic(params):
    import sympy as sp

    k, a = params
    s, t = sp.symbols("s t", positive=True)
    y = k * (1 - sp.exp(-a * t))
    g = sp.simplify(s * sp.laplace_transform(y, t, s, noconds=True))
    cl = sp.cancel(g / (1 + g))
    den = sp.Poly(sp.fraction(cl)[1], s)
    root = -den.all_coeffs()[1] / den.all_coeffs()[0]
    return sp.simplify(-1 / root)


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    k, a = params
    tau = 1 / (a * (1 + k))
    t = np.linspace(0, 10 * tau, 20001)
    _, y = step(([k * a], [1.0, a + k * a]), T=t)
    final = k * a / (a + k * a)
    t63 = t[np.argmax(y >= final * (1 - np.exp(-1)))]
    assert numbers_match(t63, tau, rtol=1e-3, atol=0)
    return sp.Rational(1, a * (1 + k))
