"""Steady-state response of a first-order lag to a constant plus a sinusoid, symbolic in t.

Conventions: config/conventions.md.

G = a/(s + a), u = c + sin(w t): y_ss = c + |G(jw)| sin(w t + angle G(jw)) by superposition
(DC gain 1 for the constant).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Superposition of steady-state responses",
    "family": "two-tone-steady-state-symbolic",
    "axis_a": "A6",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"steady-state output": "steady-state output"}

CASES = ((1, 1, 1), (2, 2, 3), (1, 1, 2), (3, 3, 1))  # (a, w, c) with w = a or other


def render(seed):
    assert isinstance(seed, int)
    a, w, c = CASES[Random(seed).randrange(len(CASES))]
    g = f"\\dfrac{{{a}}}{{s+{a}}}" if a != 1 else "\\dfrac{1}{s+1}"
    arg = "t" if w == 1 else f"{w}t"
    prompt = (
        f"The system $G(s)={g}$ is driven by $u(t)={c}+\\sin {arg}$ for $t\\geq0$. Give its "
        "steady-state output $y_{ss}(t)$ (what remains after the transient decays) as an "
        "expression in $t$."
    )
    return prompt, (a, w, c)


def solve_symbolic(params):
    import sympy as sp

    a, w, c = params
    t = sp.Symbol("t", real=True)
    gjw = sp.Integer(a) / (sp.I * w + a)
    mag, ph = sp.Abs(gjw), sp.arg(gjw)
    return sp.simplify(c + mag * sp.sin(w * t + ph))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import lsim

    from verify._lib.answer import numbers_match

    a, w, c = params
    t = sp.Symbol("t", real=True)
    expr = c + sp.sin(w * t - sp.pi / 4) / sp.sqrt(2) if w == a else None
    if expr is None:
        expr = c + a / sp.sqrt(a**2 + w**2) * sp.sin(w * t - sp.atan(sp.Rational(w, a)))
    tt = np.linspace(0, 40, 40001)
    _, y, _ = lsim(([float(a)], [1.0, float(a)]), c + np.sin(w * tt), tt)
    f = sp.lambdify(t, expr, "numpy")
    assert numbers_match(float(np.max(np.abs(y[-5000:] - f(tt[-5000:])))), 0.0, rtol=0,
                         atol=1e-6)
    return sp.simplify(expr)
