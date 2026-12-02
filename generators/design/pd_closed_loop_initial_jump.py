"""Initial jump y(0+) of a PD-controlled first-order loop's step response, symbolic.

Conventions: config/conventions.md.

T = (kd s + kp)/((1 + kd) s + 1 + kp) is biproper; by the initial value theorem
y(0+) = lim_{s->inf} T(s) = kd/(1 + kd). With P = b/(s + a): b kd/(1 + b kd).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Initial value with derivative action",
    "family": "pd-closed-loop-initial-jump",
    "axis_a": "A8",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"0^{+}": "0^{+}"}


def render(seed):
    assert isinstance(seed, int)
    b = Random(seed).choice([1, 2, 3])
    plant = "\\dfrac{1}{s+1}" if b == 1 else f"\\dfrac{{{b}}}{{s+1}}"
    prompt = (
        "The controller $C(s)=k_{p}+k_{d}s$ (with $k_{p},k_{d}>0$) is placed in unity "
        f"negative feedback around $P(s)={plant}$. Give the value $y(0^{{+}})$ of the "
        "closed-loop output just after a unit step is applied to the reference, as an "
        "expression in $k_{p}$ and $k_{d}$."
    )
    return prompt, b


def solve_symbolic(b):
    import sympy as sp

    s, kp, kd = sp.symbols("s k_p k_d", positive=True)
    loop = (kp + kd * s) * b / (s + 1)
    t = sp.cancel(loop / (1 + loop))
    return sp.simplify(sp.limit(s * t / s, s, sp.oo))


def solve_numeric(b):
    import numpy as np
    import sympy as sp
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    kp, kd = sp.symbols("k_p k_d", positive=True)
    expr = b * kd / (1 + b * kd)
    for kpv, kdv in ((2.0, 0.5), (1.0, 3.0)):
        num = [b * kdv, b * kpv]
        den = [1 + b * kdv, 1 + b * kpv]
        t = np.linspace(0, 1e-6, 11)
        _, y = step((num, den), T=t)
        assert numbers_match(float(y[0]), float(expr.subs({kp: kpv, kd: kdv})), rtol=1e-6,
                             atol=1e-9)
    return sp.simplify(expr)
