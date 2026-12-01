"""Decide BIBO stability from an impulse response given in closed form.

Conventions: config/conventions.md.

Continuous-time LTI system with h(t) given for t >= 0 (zero for t < 0). BIBO stable iff
integral of |h| over [0, inf) is finite. Variants: t^k e^{-a t} (stable), e^{-a t} cos(w t)
(stable), sin(w t)/(t + 1) (not absolutely integrable), e^{-a t} + c (constant: unstable),
t e^{-a t} sin(w t) (stable).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "BIBO stability",
    "family": "impulse-response-bibo-decision",
    "axis_a": "A2",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"bounded-input bounded-output": "bounded-input bounded-output"}

KINDS = ("tk_exp", "exp_cos", "sinc_like", "exp_plus_const", "t_exp_sin")


def _latex(kind, a, w, k, c):
    return {
        "tk_exp": f"t^{{{k}}}e^{{-{a}t}}",
        "exp_cos": f"e^{{-{a}t}}\\cos({w}t)",
        "sinc_like": f"\\dfrac{{\\sin({w}t)}}{{t+1}}",
        "exp_plus_const": f"e^{{-{a}t}}+{c}",
        "t_exp_sin": f"t\\,e^{{-{a}t}}\\sin({w}t)",
    }[kind]


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind = KINDS[seed % len(KINDS)]
    a, w, k, c = rng.randint(1, 4), rng.randint(1, 5), rng.randint(1, 3), rng.choice([1, 2, 3])
    prompt = (
        "A causal continuous-time LTI system has impulse response "
        f"$h(t)={_latex(kind, a, w, k, c)}$ for $t\\geq 0$ and $h(t)=0$ for $t<0$. Is the system "
        "bounded-input bounded-output (BIBO) stable? Answer true or false."
    )
    return prompt, (kind, a, w, k, c)


def solve_symbolic(params):
    import sympy as sp

    kind, a, w, k, c = params
    t = sp.Symbol("t", nonnegative=True)
    if kind == "sinc_like":
        # |sin(wt)|/(t+1) >= sin^2(wt)/(t+1) = (1 - cos 2wt)/(2(t+1)), whose integral diverges.
        lower = sp.integrate(1 / (2 * (t + 1)), (t, 0, sp.oo))
        return not (lower == sp.oo)
    bound = {
        "tk_exp": t**k * sp.exp(-a * t),
        "exp_cos": sp.exp(-a * t),
        "exp_plus_const": sp.exp(-a * t) + c,
        "t_exp_sin": t * sp.exp(-a * t),
    }[kind]
    return bool(sp.integrate(bound, (t, 0, sp.oo)).is_finite)


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import quad

    from verify._lib.answer import numbers_match

    kind, a, w, k, c = params
    h = {
        "tk_exp": lambda t: t**k * np.exp(-a * t),
        "exp_cos": lambda t: np.exp(-a * t) * np.cos(w * t),
        "sinc_like": lambda t: np.sin(w * t) / (t + 1),
        "exp_plus_const": lambda t: np.exp(-a * t) + c,
        "t_exp_sin": lambda t: t * np.exp(-a * t) * np.sin(w * t),
    }[kind]
    # Independent route: does int_0^T |h| keep growing as T increases tenfold?
    vals = [quad(lambda t: abs(h(t)), 0, top, limit=5000)[0] for top in (100.0, 1000.0)]
    grows = vals[1] - vals[0] > 1e-3
    assert numbers_match(float(vals[0] >= 0), 1.0, rtol=0, atol=0)
    return not grows
