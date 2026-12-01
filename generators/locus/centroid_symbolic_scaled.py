"""Root-locus asymptote centroid as a symbolic expression.

Conventions: config/conventions.md.

L(s) = K(s + m a)/(s^2 (s + p a)(s + q a)) with a > 0 symbolic and integers m, p, q. The
asymptote centroid is (sum of poles - sum of zeros)/(n - m) = -(p + q - m) a / 3.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root-locus asymptotes",
    "family": "symbolic-asymptote-centroid",
    "axis_a": "A5",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"$K>0$": "$K>0$"}


def _coef(n):
    return "" if n == 1 else str(n)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        m = rng.randint(1, 4)
        p, q = sorted(rng.sample(range(2, 9), 2))
        if (p + q - m) % 3 != 0 and m not in (p, q):
            break
    prompt = (
        "For the loop transfer function\n"
        "$$\n"
        f"L(s)=\\dfrac{{K(s+{_coef(m)}a)}}{{s^{{2}}(s+{p}a)(s+{q}a)}}\n"
        "$$\n"
        "with $K>0$ and a positive constant $a$, find the real-axis point where the "
        "root-locus asymptotes intersect (the asymptote centroid). Give it as a simplified "
        "expression in $a$."
    )
    return prompt, (m, p, q)


def solve_symbolic(params):
    import sympy as sp

    m, p, q = params
    a = sp.Symbol("a", positive=True)
    poles = [0, 0, -p * a, -q * a]
    zeros = [-m * a]
    return sp.simplify((sum(poles) - sum(zeros)) / (len(poles) - len(zeros)))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    m, p, q = params
    a = sp.Symbol("a", positive=True)
    # Independent route: for large K the far roots of D + K N approach the asymptotes; their
    # mean real part (minus the near root) converges to the centroid, here sampled at a = 1, 2.
    values = []
    for av in (1.0, 2.0):
        den = np.poly([0.0, 0.0, -p * av, -q * av])
        num = np.array([1.0, m * av])
        k = 1e9
        roots = np.roots(np.polyadd(den, k * num))
        far = sorted(roots, key=abs)[1:]
        values.append(float(np.mean([r.real for r in far])))
    slope = values[1] - values[0]
    assert numbers_match(values[0], slope, rtol=1e-3, atol=1e-6)
    exact = sp.Rational(-(p + q - m), 3) * a
    assert numbers_match(float(exact.subs(a, 1)), values[0], rtol=1e-3, atol=1e-6)
    return exact
