"""From a second-order resonant peak to the step overshoot.

Conventions: config/conventions.md.

M_r = 1/(2 zeta sqrt(1 - zeta^2)) for zeta < 1/sqrt(2); the root below 1/sqrt(2) gives zeta, and
the percent overshoot is 100 exp(-pi zeta / sqrt(1 - zeta^2)).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Frequency-time correspondence",
    "family": "resonant-peak-to-overshoot",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"percent overshoot": "percent overshoot"}

PEAKS = {2: "\\dfrac{2}{\\sqrt{3}}", 3: "\\dfrac{9\\sqrt{2}}{8}", 4: "\\dfrac{8}{\\sqrt{15}}"}


def render(seed):
    assert isinstance(seed, int)
    q = Random(seed).choice(sorted(PEAKS))
    prompt = (
        "A closed loop has the standard second-order transfer function "
        "$\\dfrac{\\omega_{n}^{2}}{s^{2}+2\\zeta\\omega_{n}s+\\omega_{n}^{2}}$ with "
        "$0<\\zeta<1/\\sqrt{2}$. The peak of its frequency-response magnitude is "
        f"$M_{{r}}={PEAKS[q]}$. What is the percent overshoot of its unit step response? Give "
        "the exact value."
    )
    return prompt, q


def _peak(q):
    import sympy as sp

    return sp.sympify({2: "2/sqrt(3)", 3: "9*sqrt(2)/8", 4: "8/sqrt(15)"}[q])


def solve_symbolic(q):
    import sympy as sp

    z = sp.Symbol("zeta", positive=True)
    roots = sp.solve(sp.Eq(4 * z**2 * (1 - z**2), 1 / _peak(q) ** 2), z)
    zeta = [r for r in roots if r < 1 / sp.sqrt(2)]
    assert len(zeta) == 1
    zeta = sp.nsimplify(zeta[0])
    return sp.simplify(100 * sp.exp(-sp.pi * zeta / sp.sqrt(1 - zeta**2)))


def solve_numeric(q):
    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    mr = float(_peak(q))

    def peak(zeta):
        w = np.linspace(0.0, 2.0, 200001)
        return np.max(np.abs(1.0 / (1 - w**2 + 2j * zeta * w)))

    zeta = brentq(lambda z: peak(z) - mr, 0.05, 0.7, xtol=1e-12)
    t = np.linspace(0, 40, 400001)
    _, y = step(([1.0], [1.0, 2 * zeta, 1.0]), T=t)
    po = 100 * (y.max() - 1.0)
    zs = sp.Rational(1, q)
    exact = 100 * sp.exp(-sp.pi * zs / sp.sqrt(1 - zs**2))
    assert numbers_match(po, float(exact), rtol=1e-4, atol=0)
    assert numbers_match(zeta, float(zs), rtol=1e-6, atol=0)
    return exact
