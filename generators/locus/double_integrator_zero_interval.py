"""Zero locations that make a double-integrator loop stable for every positive gain.

Conventions: config/conventions.md.

L = K(s+c)/(s^2 (s+a)): characteristic polynomial s^3 + a s^2 + K s + K c. Routh: stable for
all K > 0 iff c > 0 and a K > K c, i.e. 0 < c < a. Seeds draw a from a small integer set.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Zero placement for a double-integrator loop",
    "family": "double-integrator-zero-interval",
    "axis_a": "A5",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"ordered pair": "ordered pair"}


def render(seed):
    assert isinstance(seed, int)
    m = Random(seed).choice([2, 3, 4, 5, 6, 8])
    prompt = (
        f"For the unity-feedback loop $L(s)=\\dfrac{{K(s+c)}}{{s^{{2}}(s+{m})}}$, find "
        "the set of real zero locations $c$ for which the closed loop is stable for every gain "
        "$K>0$. This set is an open interval; give it as the exact ordered pair (lower end, "
        "upper end)."
    )
    return prompt, m


def solve_symbolic(m):
    import sympy as sp

    k = sp.Symbol("K", positive=True)
    a = sp.Integer(1)
    c = sp.Symbol("c", real=True)
    # Routh array of s^3 + m a s^2 + K s + K c: first column 1, m a, (m a K - K c)/(m a), K c.
    col = [m * a, sp.simplify((m * a * k - k * c) / (m * a)), k * c]
    lower = sp.solve(sp.Eq(col[2] / k, 0), c)[0]
    upper = sp.solve(sp.Eq(col[1] * m * a / k, 0), c)[0]
    assert sp.simplify(col[1].subs(c, (lower + upper) / 2)).is_positive
    return (lower, upper)


def solve_numeric(m):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    for hi in (float(m),):
        ks = np.geomspace(1e-3, 1e3, 61)
        cs = np.linspace(-0.5 * hi, 1.5 * hi, 81)
        good = [cv for cv in cs
                if all(max(np.roots([1, hi, kv, kv * cv]).real) < -1e-9 for kv in ks)]
        assert numbers_match(min(good), 0.0, rtol=0, atol=2.6e-2 * hi)
        assert numbers_match(max(good), hi, rtol=0, atol=2.6e-2 * hi)
    return (sp.Integer(0), sp.Integer(m))
