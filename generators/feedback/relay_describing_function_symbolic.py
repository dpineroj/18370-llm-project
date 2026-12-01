"""Describing function of an ideal relay, symbolic in its output level and the input amplitude.

Conventions: config/conventions.md.

For input A sin(wt) the relay output is a square wave of height M; its fundamental has amplitude
4M/pi and is in phase with the input, so N(A) = 4M/(pi A).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Describing functions",
    "family": "ideal-relay-describing-function-symbolic",
    "axis_a": "A10",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"describing function": "describing function"}

NAMES = (("M", "A"), ("D", "a"), ("h", "E"))


def render(seed):
    assert isinstance(seed, int)
    lev, amp = NAMES[Random(seed).randrange(len(NAMES))]
    prompt = (
        f"An ideal relay outputs $+{lev}$ when its input is positive and $-{lev}$ when its input "
        f"is negative. Give its describing function $N({amp})$ for the sinusoidal input "
        f"${amp}\\sin\\omega t$ as an expression in ${lev}$ and ${amp}$."
    )
    return prompt, (lev, amp)


def solve_symbolic(names):
    import sympy as sp

    lev, amp = (sp.Symbol(n, positive=True) for n in names)
    th = sp.Symbol("theta", real=True)
    # Fundamental sine coefficient b1 = (1/pi) int_0^{2pi} out sin(th); out = +M on (0, pi).
    b1 = (sp.integrate(lev * sp.sin(th), (th, 0, sp.pi))
          + sp.integrate(-lev * sp.sin(th), (th, sp.pi, 2 * sp.pi))) / sp.pi
    a1 = (sp.integrate(lev * sp.cos(th), (th, 0, sp.pi))
          + sp.integrate(-lev * sp.cos(th), (th, sp.pi, 2 * sp.pi))) / sp.pi
    assert sp.simplify(a1) == 0
    return sp.simplify(b1 / amp)


def solve_numeric(names):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    lev, amp = (sp.Symbol(n, positive=True) for n in names)
    expr = 4 * lev / (sp.pi * amp)
    th = np.linspace(0, 2 * np.pi, 2_000_001)[:-1]
    for mv, av in ((1.0, 1.0), (2.5, 0.7)):
        out = mv * np.sign(np.sin(th))
        b1 = 2 * np.mean(out * np.sin(th))
        assert numbers_match(float(expr.subs({lev: mv, amp: av})), b1 / av, rtol=1e-6, atol=0)
    return expr
