"""Choose kp for a closed-loop time constant, then report the step error, exact.

Conventions: config/conventions.md.

P = b/(s + a), unity feedback with kp: pole -(a + b kp) = -1/tau gives kp = (1/tau - a)/b; the
step error 1/(1 + b kp/a) = a tau.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Proportional design for speed and accuracy",
    "family": "time-constant-design-step-error",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"time constant": "time constant"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a, b = rng.choice([1, 2, 4]), rng.choice([1, 2, 5])
        tau = Fraction(rng.choice(["0.1", "0.05", "0.2", "0.125"]))
        if 1 / tau - a > 0:
            break
    g = f"\\dfrac{{{b}}}{{s+{a}}}"
    prompt = (
        f"A proportional controller $k_{{p}}$ is placed in unity negative feedback around "
        f"$P(s)={g}$ and chosen so that the closed-loop time constant is "
        f"${format(float(tau), 'g')}$ s. What is the resulting steady-state error to a unit "
        "step reference? Give the exact value."
    )
    return prompt, (a, b, str(tau))


def solve_symbolic(params):
    import sympy as sp

    a, b, tau = params
    tv = sp.Rational(tau)
    s, kp = sp.symbols("s k_p")
    kval = sp.solve(sp.Eq(a + b * kp, 1 / tv), kp)[0]
    loop = kval * b / (s + a)
    return sp.simplify(sp.limit(1 / (1 + loop), s, 0))


def solve_numeric(params):
    import control as ct
    import sympy as sp

    from verify._lib.answer import numbers_match

    a, b, tau = params
    tv = float(Fraction(tau))
    kp = (1 / tv - a) / b
    loop = ct.feedback(ct.tf([kp * b], [1, a]), 1)
    assert numbers_match(float(-loop.poles()[0].real), 1 / tv, rtol=1e-12, atol=0)
    err = 1 - float(ct.dcgain(loop))
    return sp.nsimplify(round(err, 12), rational=True, tolerance=1e-10)
