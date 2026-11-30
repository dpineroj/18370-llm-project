"""Signed Nyquist encirclement count for a loop with an integrator and an RHP pole.

Conventions: config/conventions.md. Graphical-reasoning pilot (Nyquist geometry).
"""

META = {
    "target_section": "q3",
    "topic": "Nyquist criterion",
    "family": "nyquist-signed-count-graphical",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "indented": "the contour detours around s = 0 by a small right half-circle",
    "clockwise": "clockwise encirclements positive, counterclockwise negative",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For unity negative feedback with $L(s)=\dfrac{2(s+3)}{s(s-1)}$, consider the full "
        r"Nyquist plot of $L$ over the standard Nyquist contour: up the imaginary axis, "
        r"indented around the pole at $s=0$ by a small half-circle into the right half-plane, "
        r"and closed by a large half-circle in the right half-plane. Count encirclements of "
        r"the point $-1$ with clockwise positive and counterclockwise negative. Give the "
        r"signed net number of clockwise encirclements as one integer.",
        (2, 3, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    k, z, p = params
    s = sp.Symbol("s")
    char = sp.Poly(sp.expand(s * (s - p) + k * (s + z)), s)
    closed_rhp = sum(1 for r in char.all_roots() if sp.re(r) > 0)
    open_rhp = 1  # the pole at s = p > 0; the pole at 0 is excluded by the indentation
    return closed_rhp - open_rhp


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    k, z, p = params

    def loop(s):
        return k * (s + z) / (s * (s - p))

    eps, big = 1e-4, 1e5
    up = 1j * np.concatenate([np.linspace(-big, -eps, 400001), np.linspace(eps, big, 400001)])
    indent = eps * np.exp(1j * np.linspace(-np.pi / 2, np.pi / 2, 20001))
    arc = big * np.exp(1j * np.linspace(np.pi / 2, -np.pi / 2, 20001))
    contour = np.concatenate([up[: len(up) // 2], indent, up[len(up) // 2 :], arc])
    path = 1 + loop(contour)
    # The contour runs clockwise around the right half-plane, so the winding of 1+L
    # about 0 computed counterclockwise equals minus the clockwise count.
    turns = np.sum(np.diff(np.unwrap(np.angle(path)))) / (2 * np.pi)
    cw = -turns
    assert numbers_match(cw, round(cw), atol=1e-3, rtol=0)
    return int(round(cw))
