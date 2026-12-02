"""Choose K for a given gain margin of K/(s+1)^3, then report the step error.

Conventions: config/conventions.md.

Phase -180 at w = sqrt 3 where |L| = K/8, so K_crit = 8 and GM = g gives K = 8/g; the step error
is 1/(1 + K) = g/(g + 8).
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Gain margin and steady-state error",
    "family": "gain-margin-then-step-error",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"gain margin": "gain margin"}


def render(seed):
    assert isinstance(seed, int)
    g = Fraction(Random(seed).choice(["2", "4", "2.5", "1.6", "5"]))
    prompt = (
        "For the unity-feedback loop $L(s)=\\dfrac{K}{(s+1)^{3}}$, the gain $K>0$ is chosen so "
        f"that the gain margin is exactly ${format(float(g), 'g')}$ (as a ratio, not in dB). "
        "What is the resulting steady-state error to a unit step reference? Give the exact value."
    )
    return prompt, str(g)


def solve_symbolic(g):
    import sympy as sp

    gv = sp.Rational(g)
    w, k = sp.symbols("omega K", positive=True)
    w180 = [r for r in sp.solve(sp.Eq(3 * sp.atan(w), sp.pi), w) if r.is_positive][0]
    kcrit = sp.simplify((1 + w180**2) ** sp.Rational(3, 2))
    kval = kcrit / gv
    return sp.nsimplify(sp.simplify(1 / (1 + kval)))


def solve_numeric(g):
    import control as ct
    import sympy as sp

    from verify._lib.answer import numbers_match

    gv = float(Fraction(g))
    k = 8.0 / gv
    gm = ct.stability_margins(ct.tf([k], [1, 3, 3, 1]))[0]
    assert numbers_match(gm, gv, rtol=1e-9, atol=0)
    loop = ct.feedback(ct.tf([k], [1, 3, 3, 1]), 1)
    err = 1 - float(ct.dcgain(loop))
    return sp.nsimplify(round(err, 12), rational=True, tolerance=1e-10)
