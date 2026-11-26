"""Bilateral transform causality. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Bilateral transform causality",
    "family": "annular-causality",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"bilateral": "Two-sided z transform."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A discrete-time LTI system has bilateral impulse-response transform "
        f"$H(z)=z/((z-{n})(z-{n + 2}))$ with region of convergence ${n}<|z|<{n + 2}$. "
        f"Does the impulse response vanish at every negative sample index? Answer "
        f"true or false.",
        n,
    )


def solve_symbolic(n):
    # A causal rational transform must converge outside its outermost pole.
    return n + 2 <= n


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    r = n + 1
    theta = 2 * np.pi * np.arange(512) / 512
    z = r * np.exp(1j * theta)
    # Invert the contour at sample -1.
    hminus = np.mean((z / ((z - n) * (z - n - 2))) / z)
    return numbers_match(float(hminus.real), 0, atol=1e-8, rtol=0)
