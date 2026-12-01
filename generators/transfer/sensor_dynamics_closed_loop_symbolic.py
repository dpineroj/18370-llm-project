"""Symbolic closed-loop transfer function with dynamic sensor feedback.

Conventions: config/conventions.md.

Forward path G(s) = K/(s + a), sensor H(s) = b/(s + c), negative feedback: the closed-loop
reference-to-output map is G/(1 + G H) = K(s + c)/((s + a)(s + c) + K b). Seeds choose which
of the parameters are symbolic and which are numbers.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Closed-loop transfer function with sensor dynamics",
    "family": "sensor-dynamics-closed-loop-symbolic",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"negative feedback": "negative feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, c = rng.sample([1, 2, 3, 4, 5, 6], 2)
    b = rng.choice([1, 2, 3, 4])
    hs = f"\\dfrac{{{b}}}{{s+{c}}}" if b != 1 else f"\\dfrac{{1}}{{s+{c}}}"
    prompt = (
        f"A plant $G(s)=\\dfrac{{K}}{{s+{a}}}$, with $K$ a positive constant, is placed in a "
        f"negative feedback loop whose sensor has transfer function $H(s)={hs}$, so the "
        "controller input is $r-y_{m}$ with $Y_{m}(s)=H(s)Y(s)$ and $Y(s)=G(s)(R(s)-Y_{m}(s))$. "
        "Find the closed-loop transfer function $Y(s)/R(s)$ as a single rational expression in "
        "$s$ and $K$, with the denominator expanded as a polynomial in $s$."
    )
    return prompt, (a, b, c)


def solve_symbolic(params):
    import sympy as sp

    a, b, c = params
    s, k = sp.symbols("s K", positive=True)
    g, h = k / (s + a), sp.Integer(b) / (s + c)
    num, den = sp.fraction(sp.cancel(g / (1 + g * h)))
    return sp.collect(sp.expand(num), s) / sp.collect(sp.expand(den), s)


def solve_numeric(params):
    import sympy as sp

    from verify._lib.answer import numbers_match

    a, b, c = params
    s, k = sp.symbols("s K", positive=True)
    y, ym, r = sp.symbols("Y Ym R")
    # Independent route: solve the two loop equations as a linear system.
    sol = sp.solve([sp.Eq(y, k / (s + a) * (r - ym)), sp.Eq(ym, b / (s + c) * y)], [y, ym])
    out = sp.cancel(sol[y] / r)
    expected = k * (s + c) / ((s + a) * (s + c) + k * b)
    for sv, kv in ((sp.Rational(1, 3), 2), (2 + sp.I, 5)):
        diff = complex((out - expected).subs({s: sv, k: kv}))
        assert numbers_match(abs(diff), 0.0, rtol=0, atol=1e-12)
    num, den = sp.fraction(out)
    return sp.collect(sp.expand(num), s) / sp.collect(sp.expand(den), s)
