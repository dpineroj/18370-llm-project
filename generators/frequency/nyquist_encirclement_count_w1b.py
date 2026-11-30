"""Clockwise Nyquist encirclements for a high-gain lag loop.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Nyquist criterion",
    "family": "nyquist-encirclement-count-w1b",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"clockwise encirclements": "net clockwise turns of L around -1"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A unity negative feedback loop has $L(s)=\dfrac{100}{(s+1)(s+2)(s+3)}$, which "
        r"has no open-loop right half-plane poles. Give the net number of clockwise "
        r"encirclements of the point $-1$ by the Nyquist plot of $L$ over the full "
        r"Nyquist contour.",
        100,
    )


def solve_symbolic(k):
    import sympy as sp

    s = sp.Symbol("s")
    char = sp.Poly(sp.expand((s + 1) * (s + 2) * (s + 3) + k), s)
    rhp = sum(1 for r in char.nroots() if sp.re(r) > 0)
    return sp.Integer(rhp - 0)


def solve_numeric(k):
    import numpy as np

    from verify._lib.answer import numbers_match

    # Count closed-loop RHP poles: with P = 0 open-loop RHP poles, N = Z - P = Z.
    char = np.polyadd(np.poly([-1, -2, -3]), [0, 0, 0, k])
    z = int(sum(r.real > 0 for r in np.roots(char)))
    # Cross-check with the winding of 1 + L along a long imaginary-axis sweep.
    w = np.linspace(-2000, 2000, 2000001)
    ret = 1 + k / ((1j * w + 1) * (1j * w + 2) * (1j * w + 3))
    winding = -np.sum(np.diff(np.unwrap(np.angle(ret)))) / (2 * np.pi)
    assert numbers_match(winding, z, atol=0.05, rtol=0)
    return z
