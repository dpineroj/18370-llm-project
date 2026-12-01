"""Decide whether imaginary-axis zeros block a sinusoidal input in steady state.

Conventions: config/conventions.md.

For stable G, the steady-state response to sin(w t) is |G(jw)| sin(w t + angle G(jw)), which is
identically zero iff G(jw) = 0. G = (s^2 + w0^2)/den blocks w = w0 only.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Transmission zeros and sinusoidal blocking",
    "family": "imaginary-zero-blocking-decision",
    "axis_a": "A6",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"steady-state output": "steady-state output"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    w0 = rng.choice([1, 2, 3, 5])
    w = w0 if seed % 2 == 0 else rng.choice([x for x in (1, 2, 3, 4, 5) if x != w0])
    poles = sorted(rng.sample([1, 2, 3, 4], 3))
    den = "".join(f"(s+{p})" for p in poles)
    prompt = (
        f"The stable system $G(s)=\\dfrac{{s^{{2}}+{w0 * w0}}}{{{den}}}$ is driven by "
        f"$u(t)=\\sin {w}t$. Is its steady-state output identically zero? Answer true or false."
    )
    return prompt, (w0, w, tuple(poles))


def solve_symbolic(params):
    import sympy as sp

    w0, w, poles = params
    s = sp.Symbol("s")
    g = (s**2 + w0**2) / sp.prod([s + p for p in poles])
    return bool(sp.simplify(g.subs(s, sp.I * w)) == 0)


def solve_numeric(params):
    import numpy as np
    from scipy.signal import lsim

    from verify._lib.answer import numbers_match

    w0, w, poles = params
    t = np.linspace(0, 60, 120001)
    _, y, _ = lsim(([1.0, 0.0, float(w0 * w0)], np.poly([-p for p in poles])),
                   np.sin(w * t), t)
    tail = float(np.max(np.abs(y[-20000:])))
    assert numbers_match(float(np.isfinite(tail)), 1.0, rtol=0, atol=0)
    return tail < 1e-6
