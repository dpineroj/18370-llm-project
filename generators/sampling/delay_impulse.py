"""Impulse sequence of a pure delay. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Impulse sequence of a pure delay",
    "family": "delay-impulse",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {
    "initial rest": "Causal zero-state discrete response.",
    "unit sample": "Amplitude one only at k=0.",
    "Kronecker delta": "Discrete index convention.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n >= 1
    return (
        f"At initial rest a discrete-time filter has transfer $H(z)=z^{{-{n}}}$, "
        "using $z^{-1}$ for one sample of delay. The input is the unit sample at "
        "$k=0$, with integer sample index $k$. Give the exact impulse response $h[k]$ "
        "as a shifted Kronecker delta (the two indices must coincide).",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.KroneckerDelta(sp.Symbol("k", integer=True), n)


def solve_numeric(n):
    import numpy as np
    import sympy as sp
    from scipy.signal import lfilter

    from verify._lib.answer import numbers_match

    impulse = np.eye(1, n + 3).ravel()
    response = lfilter([0] * n + [1], [1], impulse)
    indices = np.flatnonzero(response)
    assert len(indices) == 1 and numbers_match(response[indices[0]], 1, atol=0, rtol=0)
    return sp.KroneckerDelta(sp.Symbol("k", integer=True), int(indices[0]))
