"""Classify steady-state tracking error (zero, finite, unbounded) from loop type and input order.

Conventions: config/conventions.md.

For a stable unity-feedback loop of type n and reference t^m/m!: error 0 if m < n, finite and
nonzero if m = n, unbounded if m > n.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Steady-state error classes",
    "family": "error-class-choice",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
    "choices": ("zero", "finite nonzero", "unbounded"),
}
CONVENTIONS = {"steady-state tracking error": "steady-state tracking error"}

LOOPS = {
    0: ("\\dfrac{10(s+2)}{(s+1)(s+5)}", (10, 20), (1, 6, 5)),
    1: ("\\dfrac{10(s+2)}{s(s+5)}", (10, 20), (1, 5, 0)),
    2: ("\\dfrac{10(s+2)}{s^{2}(s+5)}", (10, 20), (1, 5, 0, 0)),
}
INPUTS = {0: "the unit step $r(t)=1$", 1: "the unit ramp $r(t)=t$",
          2: "the parabolic reference $r(t)=t^{2}/2$"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    n, m = rng.randrange(3), rng.randrange(3)
    text = LOOPS[n][0]
    prompt = (
        f"A unity negative-feedback loop with $L(s)={text}$ is driven by {INPUTS[m]}, for "
        "$t\\geq0$. Is the steady-state tracking error zero, finite and nonzero, or unbounded? "
        "Answer with exactly one of: zero, finite nonzero, unbounded."
    )
    return prompt, (n, m)


def solve_symbolic(params):
    import sympy as sp

    n, m = params
    s = sp.Symbol("s")
    num, den = (sp.Poly(c, s).as_expr() for c in LOOPS[n][1:])
    cl_den = sp.Poly(den + num, s)
    assert all(sp.re(r) < 0 for r in cl_den.all_roots())
    e = sp.limit(s * (1 / s ** (m + 1)) / (1 + num / den), s, 0)
    if e == 0:
        return "zero"
    return "unbounded" if e in (sp.oo, -sp.oo, sp.zoo) else "finite nonzero"


def solve_numeric(params):
    import numpy as np
    from scipy.signal import lsim

    from verify._lib.answer import numbers_match

    n, m = params
    num, den = (np.array(c, float) for c in LOOPS[n][1:])
    # E/R = den/(den + num)
    cl = np.polyadd(den, num)
    t = np.linspace(0, 80, 80001)
    r = t**m / [1, 1, 2][m]
    _, e, _ = lsim((den, cl), r, t)
    late, later = abs(e[-20001]), abs(e[-1])
    assert numbers_match(float(np.isfinite(later)), 1.0, rtol=0, atol=0)
    if later < 1e-6:
        return "zero"
    return "unbounded" if later > 1.2 * late + 1e-6 else "finite nonzero"
