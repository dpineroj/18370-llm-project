"""Decide whether a two-real-pole system with a left-half-plane zero overshoots its step.

Conventions: config/conventions.md.

G(s) = (p1 p2 / z)(s + z)/((s + p1)(s + p2)) (unit DC gain), 0 < p1 < p2, z > 0. The step
response overshoots iff the impulse response changes sign for some t > 0, which happens iff the
zero lies to the right of the slower pole (z < p1).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Effect of a zero on the step response",
    "family": "zero-induced-overshoot-decision",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"zero initial conditions": "zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    want = seed % 2 == 0
    while True:
        p1, p2 = sorted(rng.sample([1, 2, 3, 4, 5, 6, 8], 2))
        z = rng.choice([0.5, 1, 1.5, 2, 3, 4, 5, 7, 9, 12])
        if z in (p1, p2) or (z < p1) != want:
            continue
        break
    zs = format(z, "g")
    prompt = (
        f"The system $G(s)=\\dfrac{{{p1 * p2}(s+{zs})}}{{{zs}(s+{p1})(s+{p2})}}$ has unit DC gain. "
        "Starting from zero initial conditions it receives a unit step. Does its output ever "
        "exceed the final value 1? Answer true or false."
    )
    return prompt, (p1, p2, str(z))


def solve_symbolic(params):
    import sympy as sp

    p1, p2, z = params[0], params[1], sp.Rational(params[2])
    s = sp.Symbol("s")
    k = sp.Rational(p1 * p2) / z
    # Impulse response h(t) = A e^{-p1 t} + B e^{-p2 t} with h(0+) = A + B = k > 0. The step
    # response is y(t) = 1 - int_t^oo h, so y exceeds 1 iff h < 0 on some tail [t, oo), which
    # happens iff the slow-mode coefficient A is negative.
    parts = sp.apart(k * (s + z) / ((s + p1) * (s + p2)), s)
    a = sp.simplify(sp.limit(parts * (s + p1), s, -p1))
    b = sp.simplify(sp.limit(parts * (s + p2), s, -p2))
    assert sp.simplify(a + b - k) == 0  # h(0+) equals the leading coefficient k
    return bool(a < 0)


def solve_numeric(params):
    import numpy as np
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    p1, p2, z = params[0], params[1], float(params[2])
    k = p1 * p2 / z
    t = np.linspace(0, 40.0 / p1, 400001)
    _, y = step(([k, k * z], [1.0, p1 + p2, p1 * p2]), T=t)
    excess = float(np.max(y)) - 1.0
    # Either a clear overshoot or none at all (a monotone response approaches 1 from below).
    clear = excess > 1e-4
    assert numbers_match(float(y[-1]), 1.0, rtol=0, atol=1e-6)  # settled at the unit DC gain
    assert clear or excess < 1e-9
    return bool(clear)
