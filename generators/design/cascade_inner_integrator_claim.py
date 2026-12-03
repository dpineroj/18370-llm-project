"""Does a plant integrator inside an inner loop give zero outer step error? True/false.

Conventions: config/conventions.md.

P = 1/s, inner loop u = k1 (v - y): y/v = k1/(s + k1), a type-0 block. Outer P control gives
step error 1/(1 + k2) (false); outer integral or PI control restores type 1 (true).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Cascade loops and system type",
    "family": "cascade-inner-integrator-claim",
    "axis_a": "A3",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"steady-state error": "steady-state error"}

OUTER = {0: ("proportional", "v=k_{2}(r-y)"),
         1: ("integral", "v=k_{2}\\int_{0}^{t}(r-y)\\,d\\tau"),
         2: ("PI", "v=k_{2}(r-y)+k_{3}\\int_{0}^{t}(r-y)\\,d\\tau")}


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(3)
    name, law = OUTER[k]
    gains = "$k_{2}>0$" if k < 2 else "$k_{2},k_{3}>0$"
    prompt = (
        "The plant is $P(s)=1/s$ with output $y$. An inner loop applies $u=k_{1}(v-y)$ with "
        f"$k_{{1}}>0$, and an outer {name} loop sets ${law}$ with {gains}; the gains make the "
        "closed loop stable. Claim: because the plant contains an integrator, the "
        "steady-state error $r-y$ to a unit step reference is zero. Is the claim true or false?"
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    s, k1, k2, k3 = sp.symbols("s k_1 k_2 k_3", positive=True)
    inner = sp.cancel((k1 / s) / (1 + k1 / s))
    outer = {0: k2, 1: k2 / s, 2: k2 + k3 / s}[k]
    loop = sp.cancel(outer * inner)
    err = sp.limit(s * (1 / s) / (1 + loop), s, 0)
    return bool(sp.simplify(err) == 0)


def solve_numeric(k):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    k1, k2, k3 = 2.0, 1.5, 0.8

    def f(t, x):
        y, z = x  # z integrates r - y
        e = 1.0 - y
        v = {0: k2 * e, 1: k2 * z, 2: k2 * e + k3 * z}[k]
        return [k1 * (v - y), e]

    sol = solve_ivp(f, (0, 200), [0.0, 0.0], rtol=1e-11, atol=1e-12)
    err = 1.0 - sol.y[0, -1]
    if k == 0:
        assert numbers_match(err, 1 / (1 + k2), rtol=1e-7, atol=0)
    return bool(abs(err) < 1e-6 and np.isfinite(err))
