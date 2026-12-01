"""Velocity error constant of a type-1 loop with symbolic gain.

Conventions: config/conventions.md.

L(s) = K(s + z)/(s(s + p)(s + q)) gives K_v = lim s L(s) = K z/(p q); the steady-state error to a
unit ramp is its reciprocal. Seeds ask for one or the other.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Steady-state error constants",
    "family": "velocity-constant-symbolic",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "unity negative feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    z = rng.choice([1, 2, 3, 5])
    p, q = sorted(rng.sample([2, 3, 4, 6, 8, 10], 2))
    want = "constant" if seed % 2 == 0 else "error"
    ask = ("the velocity error constant $K_{v}$" if want == "constant" else
           "the steady-state error $e_{ss}=\\lim_{t\\to\\infty}(r(t)-y(t))$ for the unit ramp "
           "$r(t)=t$")
    prompt = (
        f"The loop $L(s)=\\dfrac{{K(s+{z})}}{{s(s+{p})(s+{q})}}$, with $K>0$ small enough for the "
        f"closed loop to be stable, is used in unity negative feedback. Find {ask} as an "
        "expression in $K$."
    )
    return prompt, (z, p, q, want)


def solve_symbolic(params):
    import sympy as sp

    z, p, q, want = params
    s, k = sp.symbols("s K", positive=True)
    kv = sp.limit(s * k * (s + z) / (s * (s + p) * (s + q)), s, 0)
    return sp.simplify(kv if want == "constant" else 1 / kv)


def solve_numeric(params):
    import sympy as sp

    from verify._lib.answer import numbers_match

    z, p, q, want = params
    s, k = sp.symbols("s K", positive=True)
    # Independent route: final value theorem on the error E = R/(1 + L) for R = 1/s^2.
    err = sp.limit(s * (1 / s**2) / (1 + k * (s + z) / (s * (s + p) * (s + q))), s, 0)
    out = sp.simplify(1 / err if want == "constant" else err)
    assert numbers_match(float(out.subs(k, 2)), float(solve_symbolic(params).subs(k, 2)),
                         rtol=1e-12, atol=0)
    return out
