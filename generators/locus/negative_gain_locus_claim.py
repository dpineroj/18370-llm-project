"""Which real-axis segments lie on the negative-gain (complementary) root locus.

Conventions: config/conventions.md.

1 + K L(s) = 0 with K < 0: a real point s is on the locus iff K = -1/L(s) < 0, i.e. L(s) > 0.
For L = 1/((s + p)(s + q)), p < q: L > 0 for s > -p and s < -q, L < 0 between the poles.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Negative-gain root locus",
    "family": "negative-gain-locus-claim",
    "axis_a": "A5",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"root locus": "root locus"}


def _segment(kind, p, q):
    return {0: f"-{q}<s<-{p}", 1: f"s>-{p}", 2: f"s<-{q}"}[kind]


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind = rng.randrange(3)
    p, q = rng.choice([(1, 2), (1, 3), (2, 5)])
    prompt = (
        f"For the characteristic equation $1+KL(s)=0$ with $L(s)=\\dfrac{{1}}{{(s+{p})(s+{q})}}$, "
        "consider only negative gains $K<0$. Claim: the whole real-axis segment "
        f"${_segment(kind, p, q)}$ belongs to the root locus for $K<0$. Is the claim true or "
        "false?"
    )
    return prompt, (kind, p, q)


def solve_symbolic(params):
    import sympy as sp

    kind, p, q = params
    s = sp.Symbol("s", real=True)
    gain = sp.simplify(-(s + p) * (s + q))  # K = -1/L(s) on the real axis
    lo, hi = {0: (-q, -p), 1: (-p, sp.oo), 2: (-sp.oo, -q)}[kind]
    negative = sp.solve_univariate_inequality(gain < 0, s, relational=False)
    return bool(sp.Interval.open(lo, hi).is_subset(negative))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    kind, p, q = params
    lo, hi = {0: (-q, -p), 1: (-p, -p + 50), 2: (-q - 50, -q)}[kind]
    tests = np.linspace(lo, hi, 2003)[1:-1]
    on = []
    for x in tests:
        gain = -(x + p) * (x + q)
        if gain >= 0:
            on.append(False)
            continue
        roots = np.roots([1.0, p + q, p * q + gain])
        on.append(bool(numbers_match(float(np.min(np.abs(roots - x))), 0.0, rtol=0,
                                     atol=1e-6)))
    return bool(all(on))
