"""Natural frequency from measured percent overshoot and peak time.

Conventions: config/conventions.md.

OS = 100 exp(-pi zeta/sqrt(1 - zeta^2)) fixes zeta; t_p = pi/omega_d fixes omega_d; then
omega_n = omega_d/sqrt(1 - zeta^2).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Second-order specifications",
    "family": "overshoot-peak-time-to-natural-frequency",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"percent overshoot": "percent overshoot"}

# (overshoot exponent tex, its sympy form = pi zeta/sqrt(1-zeta^2), peak time tex, sympy)
CASES = [
    ("\\pi/\\sqrt{3}", "pi/sqrt(3)", "\\pi/\\sqrt{3}", "pi/sqrt(3)"),
    ("\\pi/\\sqrt{3}", "pi/sqrt(3)", "\\pi/(2\\sqrt{3})", "pi/(2*sqrt(3))"),
    ("\\pi", "pi", "\\pi/2", "pi/2"),
    ("\\pi/\\sqrt{15}", "pi/sqrt(15)", "\\pi/\\sqrt{15}", "pi/sqrt(15)"),
]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    os_tex, _, tp_tex, _ = CASES[k]
    prompt = (
        "A standard underdamped second-order system "
        "$\\dfrac{\\omega_{n}^{2}}{s^{2}+2\\zeta\\omega_{n}s+\\omega_{n}^{2}}$ has a unit-step "
        f"percent overshoot of $100e^{{-{os_tex}}}$ percent and a peak time of ${tp_tex}$ s. "
        "What is its natural frequency $\\omega_{n}$ in rad/s? Give the exact value."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    _, os_s, _, tp_s = CASES[k]
    z = sp.Symbol("zeta", positive=True)
    zeta = [v for v in sp.solve(sp.Eq(sp.pi * z / sp.sqrt(1 - z**2), sp.sympify(os_s)), z)
            if v < 1]
    assert len(zeta) == 1
    wd = sp.pi / sp.sympify(tp_s)
    return sp.nsimplify(sp.simplify(wd / sp.sqrt(1 - zeta[0] ** 2)))


def solve_numeric(k):
    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    _, os_s, _, tp_s = CASES[k]
    os_target = float(sp.exp(-sp.sympify(os_s)))
    tp_target = float(sp.sympify(tp_s))

    def response(zeta, wn):
        t = np.linspace(0, 6 * tp_target, 600001)
        _, y = step(([wn * wn], [1.0, 2 * zeta * wn, wn * wn]), T=t)
        i = int(np.argmax(y))
        return float(y[i] - 1.0), float(t[i])

    zeta = brentq(lambda zz: response(zz, 1.0)[0] - os_target, 0.05, 0.95, xtol=1e-12)
    tp_unit = response(zeta, 1.0)[1]  # peak time scales as 1/omega_n
    wn = tp_unit / tp_target
    z = sp.Symbol("zeta", positive=True)
    zeta_s = [v for v in sp.solve(sp.Eq(sp.pi * z / sp.sqrt(1 - z**2), sp.sympify(os_s)), z)
              if v < 1][0]
    exact = sp.nsimplify(sp.simplify(sp.pi / sp.sympify(tp_s) / sp.sqrt(1 - zeta_s**2)))
    assert numbers_match(wn, float(exact), rtol=1e-4, atol=0)
    return exact
