"""Identify a type-1 plant from two exact Bode magnitude readings.

Conventions: config/conventions.md. Graphical-reasoning pilot (Bode data in text).
"""

META = {
    "target_section": "q3",
    "topic": "System identification from frequency response",
    "family": "bode-points-identify-graphical",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {
    "positive constants": "K > 0 and a > 0",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant is known to have the form $G(s)=\dfrac{K}{s(s+a)}$ with positive constants "
        r"$K$ and $a$. Two points read exactly off its Bode magnitude plot are "
        r"$|G(j1)|=2\sqrt{5}$ and $|G(j2)|=5\sqrt{2}/4$, with frequencies in rad/s. Report "
        r"the ordered pair $(K,a)$. Give exact values.",
        (1, 2),
    )


def solve_symbolic(freqs):
    import sympy as sp

    k, a = sp.symbols("k a", positive=True)
    w1, w2 = freqs
    m1, m2 = 2 * sp.sqrt(5), 5 * sp.sqrt(2) / 4
    eqs = [k**2 - m1**2 * w1**2 * (w1**2 + a**2), k**2 - m2**2 * w2**2 * (w2**2 + a**2)]
    sol = sp.solve(eqs, [k, a], dict=True)
    assert len(sol) == 1
    return sp.Tuple(sol[0][k], sol[0][a])


def solve_numeric(freqs):
    import numpy as np
    from scipy.optimize import fsolve

    from verify._lib.answer import numbers_match

    w1, w2 = freqs
    m1, m2 = 2 * np.sqrt(5), 5 * np.sqrt(2) / 4

    def resid(p):
        k, a = p
        g1 = abs(k / (1j * w1 * (1j * w1 + a)))
        g2 = abs(k / (1j * w2 * (1j * w2 + a)))
        return [g1 - m1, g2 - m2]

    k, a = fsolve(resid, [5.0, 1.0], xtol=1e-14)
    assert numbers_match(max(abs(np.array(resid([k, a])))), 0.0, atol=1e-10, rtol=0)
    return (float(k), float(a))
