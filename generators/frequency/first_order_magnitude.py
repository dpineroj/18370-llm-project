"""Gain of a first-order lag at its corner frequency.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Frequency response magnitude",
    "family": "first-order-corner-gain",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"frequency response": "G evaluated at s = j omega"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For $G(s)=\dfrac{100}{s+10}$ with time in seconds, give the exact magnitude "
        r"$|G(j10)|$ of the frequency response at $10$ rad/s.",
        (100, 10, 10),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, w = params
    return sp.nsimplify(sp.Abs(k / (sp.I * w + a)))


def solve_numeric(params):
    from scipy import signal

    from verify._lib.answer import numbers_match

    k, a, w = params
    _, h = signal.freqs([k], [1, a], worN=[w])
    assert numbers_match(abs(h[0]) ** 2, k**2 / (a**2 + w**2), atol=1e-9, rtol=0)
    return float(abs(h[0]))
