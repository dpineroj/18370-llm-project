"""Prefilter gain for unit closed-loop DC gain with a non-unity sensor, symbolic.

Conventions: config/conventions.md.

Y/R = N G/(1 + G h), G = K/(s + a): DC value N K/(a + K h) = 1 gives N = (a + K h)/K.
For G = K/(s(s + a)) (type 1) the DC value is N/h, so N = h.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Reference prefilter design",
    "family": "prefilter-with-sensor-gain-symbolic",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"prefilter": "prefilter"}


def render(seed):
    assert isinstance(seed, int)
    type1 = Random(seed).randrange(2) == 1
    g = "\\dfrac{K}{s(s+a)}" if type1 else "\\dfrac{K}{s+a}"
    prompt = (
        f"The plant $G(s)={g}$ (with $K,a>0$) is in a negative-feedback loop whose sensor has "
        "constant gain $h>0$, and the reference passes through a constant prefilter $N$ "
        "before the summing junction (plant input $=Nr-hy$). Assuming the loop is stable, "
        "give the value of $N$ that makes the closed-loop DC gain from $r$ to $y$ equal to 1, "
        "as an expression in $K$, $a$ and $h$."
    )
    return prompt, type1


def solve_symbolic(type1):
    import sympy as sp

    s, k, a, h, n = sp.symbols("s K a h N", positive=True)
    g = k / (s * (s + a)) if type1 else k / (s + a)
    dc = sp.limit(n * g / (1 + g * h), s, 0)
    return sp.simplify(sp.solve(sp.Eq(dc, 1), n)[0])


def solve_numeric(type1):
    import control as ct
    import sympy as sp

    from verify._lib.answer import numbers_match

    k, a, h = sp.symbols("K a h", positive=True)
    expr = h if type1 else (a + k * h) / k
    for kv, av, hv in ((2.0, 3.0, 0.5), (5.0, 1.0, 2.0)):
        g = ct.tf([kv], [1.0, av, 0.0] if type1 else [1.0, av])
        nv = float(expr.subs({k: kv, a: av, h: hv}))
        loop = nv * ct.feedback(g, hv)
        assert numbers_match(float(ct.dcgain(loop)), 1.0, rtol=1e-9, atol=0)
    return expr
