"""Steady-state ramp error of a type-1 discrete loop, as a function of the gain.

Conventions: config/conventions.md.

L(z) = K (z + c)/((z - 1)(z - p)), r[k] = k T: K_v = lim_{z->1} (z - 1) L(z) / T
= K (1 + c)/((1 - p) T), and the error is 1/K_v = (1 - p) T/(K (1 + c)).
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Discrete-time steady-state error",
    "family": "discrete-integrator-ramp-error",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"sample period": "sample period"}

CASES = [("1", "0.5", "0.1"), ("0.5", "0.5", "0.1"), ("1", "0.8", "0.2"), ("0.5", "0.6", "0.5")]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    c, p, t = CASES[k]
    prompt = (
        "A discrete-time unity negative-feedback loop has open-loop transfer function "
        f"$L(z)=\\dfrac{{K(z+{c})}}{{(z-1)(z-{p})}}$ with sample period $T={t}$ s, and $K>0$ "
        "is small enough that the loop is stable. Give the steady-state error "
        "$e[k]=r[k]-y[k]$ to the unit ramp $r[k]=kT$ as an expression in $K$."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    c, p, t = (sp.Rational(Fraction(v)) for v in CASES[k])
    z, K = sp.Symbol("z"), sp.Symbol("K", positive=True)
    L = K * (z + c) / ((z - 1) * (z - p))
    # Ramp R(z) = T z/(z - 1)^2; final value of e: lim (z - 1) E(z).
    E = t * z / (z - 1) ** 2 / (1 + L)
    return sp.simplify(sp.limit((z - 1) * E, z, 1))


def solve_numeric(k):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    c, p, t = (float(Fraction(v)) for v in CASES[k])
    K = sp.Symbol("K", positive=True)
    cs, ps, ts = (sp.Rational(Fraction(v)) for v in CASES[k])
    expr = (1 - ps) * ts / (K * (1 + cs))
    for kv in (0.05, 0.1):
        assert np.all(np.abs(np.roots([1.0, kv - 1 - p, p + kv * c])) < 1)
        # Difference equation of y/r = K(z + c)/((z - 1)(z - p) + K(z + c)).
        den = [1.0, kv - 1 - p, p + kv * c]
        num = [0.0, kv, kv * c]
        n = 20000
        r = np.arange(n) * t
        y = np.zeros(n)
        for i in range(n):
            acc = sum(num[j] * r[i - j] for j in range(3) if i - j >= 0)
            acc -= sum(den[j] * y[i - j] for j in range(1, 3) if i - j >= 0)
            y[i] = acc
        assert numbers_match(r[-1] - y[-1], float(expr.subs(K, kv)), rtol=1e-8, atol=0)
    return expr
