"""Whether adding a zero makes a type-1 loop stable for all gains.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Effect of a zero on the root locus",
    "family": "added-zero-stability-claim-w1b",
    "axis_a": "A5",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"positive gain": "K > 0", "unity negative feedback": "1 + L(s) = 0"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A unity negative feedback loop has $L(s)=\dfrac{K(s+1)}{s(s+2)}$. True or "
        r"false: the closed loop is asymptotically stable for every positive gain "
        r"$K>0$. Answer true or false.",
        (1, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p = params
    k = sp.Symbol("k", positive=True)
    # Characteristic s^2 + (p + k) s + k z: Hurwitz iff both coefficients positive.
    return bool(sp.ask(sp.Q.positive(p + k)) and sp.ask(sp.Q.positive(k * z)))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    z, p = params
    worst = max(
        max(np.roots(np.polyadd(np.poly([0, -p]), k * np.array([1, z]))).real)
        for k in np.logspace(-4, 4, 4001)
    )
    assert numbers_match(min(worst, 0.0), worst, atol=0, rtol=0)
    return bool(worst < 0)
