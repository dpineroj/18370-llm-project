"""Read zeta and omega_n off an impulse response proportional to e^{-sigma t} sin(omega_d t).

Conventions: config/conventions.md.

Poles -sigma +- i omega_d: omega_n = sqrt(sigma^2 + omega_d^2), zeta = sigma/omega_n.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Second-order parameters from a response",
    "family": "impulse-response-to-damping",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"impulse response": "impulse response"}

CASES = [(1, 2), (2, 1), (3, 4), (1, 1)]


def _exp(sig):
    return "e^{-t}" if sig == 1 else f"e^{{-{sig}t}}"


def _sin(wd):
    return "\\sin t" if wd == 1 else f"\\sin({wd}t)"


def render(seed):
    assert isinstance(seed, int)
    sig, wd = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        "A standard second-order system "
        "$\\dfrac{\\omega_{n}^{2}}{s^{2}+2\\zeta\\omega_{n}s+\\omega_{n}^{2}}$ with "
        f"$0<\\zeta<1$ has an impulse response proportional to ${_exp(sig)}{_sin(wd)}$ for "
        "$t\\geq0$. Give $(\\zeta,\\omega_{n})$ as exact values."
    )
    return prompt, (sig, wd)


def solve_symbolic(params):
    import sympy as sp

    sig, wd = params
    z, wn = sp.symbols("zeta omega_n", positive=True)
    sol = sp.solve([sp.Eq(z * wn, sig), sp.Eq(wn * sp.sqrt(1 - z**2), wd)], [z, wn], dict=True)
    sol = [d for d in sol if d[z] < 1]
    assert len(sol) == 1
    return (sp.nsimplify(sol[0][z]), sp.nsimplify(sol[0][wn]))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import impulse

    from verify._lib.answer import numbers_match

    sig, wd = params
    wn = float(np.hypot(sig, wd))
    zeta = sig / wn
    t = np.linspace(0.05, 4, 80)
    _, g = impulse(([wn * wn], [1.0, 2 * zeta * wn, wn * wn]), T=t)
    shape = np.exp(-sig * t) * np.sin(wd * t)
    mask = np.abs(shape) > 1e-3
    ratio = g[mask] / shape[mask]
    assert numbers_match(float(ratio.max() - ratio.min()), 0.0, rtol=0, atol=1e-6)
    wn_s = sp.sqrt(sig**2 + wd**2)
    return (sp.nsimplify(sig / wn_s), wn_s)
