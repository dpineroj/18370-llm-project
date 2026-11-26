"""Largest stabilizing gain of a delayed type-1 loop, to 4 significant figures.

Conventions: config/conventions.md. Pilot style P (stated precision, no closed form).
"""

META = {
    "target_section": "q3",
    "topic": "Stability of a loop with time delay",
    "family": "delay-ultimate-gain",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A plant with a pure transport delay is controlled with a proportional gain "
        "$K>0$ in unity negative feedback, so the loop transfer function is "
        "$L(s)=\\dfrac{K e^{-0.5 s}}{s(s+1)}$ with time in seconds. The closed loop is "
        "stable for all sufficiently small $K>0$. Find the supremum of the gains $K$ for "
        "which the closed loop is stable. Give $K$ to 4 significant figures.",
        0.5,
    )


def solve_symbolic(delay):
    import sympy as sp

    # Phase crossover: atan(w) + delay*w = pi/2; then |L(jw)| = 1 gives K = w sqrt(1+w^2).
    w = sp.nsolve(sp.atan(sp.Symbol("w")) + delay * sp.Symbol("w") - sp.pi / 2, 1.3)
    return w * sp.sqrt(1 + w**2)


def solve_numeric(delay):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def loop(w):
        return np.exp(-1j * delay * w) / (1j * w * (1j * w + 1))

    # Independent route: the first crossing of the negative real axis is where
    # Im L(jw) changes sign with Re L < 0; the critical gain puts it on -1.
    w = np.linspace(1e-3, 10, 200001)
    im = loop(w).imag
    i = int(np.nonzero((np.sign(im[:-1]) != np.sign(im[1:])) & (loop(w[:-1]).real < 0))[0][0])
    wc = brentq(lambda x: loop(x).imag, w[i], w[i + 1], xtol=1e-15)
    gain = -1 / loop(wc).real
    assert numbers_match(gain * loop(wc).real, -1.0, rtol=1e-12, atol=0)
    return gain
