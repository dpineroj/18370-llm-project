"""Sum of a scalar discrete free response via the z-transform evaluated at z = 1.

Conventions: config/conventions.md.

x[k] = a^k x0 has X(z) = x0 z/(z - a); for |a| < 1 the sum over k is X(1) = x0/(1 - a).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "z-transform of a free response",
    "family": "discrete-free-response-sum",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"z-transform": "z-transform"}

# (a as text, a as sympy text, x0)
CASES = [("0.5", "1/2", 4), ("-0.5", "-1/2", 3), ("0.8", "4/5", 2), ("0.25", "1/4", 6)]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    a_txt, _, x0 = CASES[k]
    prompt = (
        f"The scalar system $x[k+1]={a_txt}\\,x[k]$ starts from $x[0]={x0}$. Using the "
        "z-transform $X(z)$ of the sequence $x[k]$, give $\\sum_{k=0}^{\\infty}x[k]$. Give the "
        "exact value."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    _, a_s, x0 = CASES[k]
    a = sp.Rational(a_s)
    z = sp.Symbol("z")
    X = x0 * z / (z - a)
    return sp.nsimplify(X.subs(z, 1))


def solve_numeric(k):
    import sympy as sp

    from verify._lib.answer import numbers_match

    _, a_s, x0 = CASES[k]
    a = float(sp.Rational(a_s))
    total, x = 0.0, float(x0)
    for _ in range(400):
        total += x
        x *= a
    exact = sp.Rational(x0) / (1 - sp.Rational(a_s))
    assert numbers_match(total, float(exact), rtol=1e-12, atol=0)
    return exact
