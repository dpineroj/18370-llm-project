"""Integrated error after a step load disturbance under PI control.

Conventions: config/conventions.md.

r = 0, unit step load d at the plant input: E(s) = -P/(s(1 + P C)). The integral of e equals
E(0) = -P(0)/(P(0) k_i) = -1/k_i for any stable loop with P(0) != 0.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Integral action and load disturbances",
    "family": "pi-load-error-integral",
    "axis_a": "A8",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"load disturbance": "load disturbance"}

PLANTS = {
    0: ("\\dfrac{1}{(s+1)^{2}}", [1.0], [1.0, 2.0, 1.0]),
    1: ("\\dfrac{2}{(s+1)(s+3)}", [2.0], [1.0, 4.0, 3.0]),
    2: ("\\dfrac{3}{s+2}", [3.0], [1.0, 2.0]),
}


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(3)
    prompt = (
        f"A stable plant $P(s)={PLANTS[k][0]}$ is in unity negative feedback with the PI "
        "controller $C(s)=k_{p}+\\dfrac{k_{i}}{s}$, and the gains $k_{p},k_{i}>0$ make the loop "
        "stable. With the reference held at zero, a unit step load disturbance is added at the "
        "plant input. Give $\\int_{0}^{\\infty}e(t)\\,dt$, where $e=r-y$, as an expression in "
        "$k_{p}$ and $k_{i}$."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    s, kp, ki = sp.symbols("s k_p k_i", positive=True)
    num, den = PLANTS[k][1:]
    p = sp.Poly(num, s).as_expr() / sp.Poly(den, s).as_expr()
    c = kp + ki / s
    e = -p / (1 + p * c) / s
    return sp.simplify(sp.limit(sp.cancel(e), s, 0))


def solve_numeric(k):
    import numpy as np
    import sympy as sp
    from scipy.integrate import trapezoid
    from scipy.signal import lsim

    from verify._lib.answer import numbers_match

    kp_s, ki_s = sp.symbols("k_p k_i", positive=True)
    num, den = (np.array(v) for v in PLANTS[k][1:])
    for kp, ki in ((1.0, 0.5), (2.0, 1.5)):
        # E/D = -P s / (s den + num (kp s + ki)).
        cl_den = np.polyadd(np.polymul([1.0, 0.0], den), np.polymul(num, [kp, ki]))
        assert np.all(np.roots(cl_den).real < 0)
        cl_num = -np.polymul(num, [1.0, 0.0])
        t = np.linspace(0, 120, 24001)
        _, e, _ = lsim((cl_num, cl_den), np.ones_like(t), t)
        assert numbers_match(float(trapezoid(e, t)), -1 / ki, rtol=1e-4, atol=0)
    return -1 / ki_s
