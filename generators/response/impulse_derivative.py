"""Causal response to an impulse derivative. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Causal response to an impulse derivative",
    "family": "impulse-derivative",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
    "choices": ["A", "B", "C"],
}
CONVENTIONS = {
    "initial rest": "The state is zero before the distributional input.",
    "Dirac impulse": "Derivative is with respect to normalized time.",
    "strictly positive time": "Only the ordinary post-impulse waveform is requested.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"In normalized continuous time a causal system at initial rest for $t<0$ obeys "
        f"$y''+{2 * n}y'+{n * n}y=\\delta'(t)$, where the right side is the derivative of "
        "the unit Dirac impulse. Derive the response at strictly positive time. "
        f"A: $t e^{{-{n}t}}$. B: $(1+{n}t)e^{{-{n}t}}$. "
        f"C: $(1-{n}t)e^{{-{n}t}}$. Give the letter of the exact expression.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t", positive=True)
    # Differentiate the ordinary impulse response, whose value at zero is zero.
    wave = sp.diff(t * sp.exp(-n * t), t)
    return "C" if sp.simplify(wave / sp.exp(-n * t)) == 1 - n * t else "B"


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    # Matching delta-prime and delta coefficients gives jumps [y]=1, [y']=-2n.
    x = expm(np.array([[0, 1], [-n * n, -2 * n]]) / n) @ np.array([1, -2 * n])
    # At t=1/n only C vanishes.
    return "C" if numbers_match(x[0], 0, atol=1e-12, rtol=0) else "A"
