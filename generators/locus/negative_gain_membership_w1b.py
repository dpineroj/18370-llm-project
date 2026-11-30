"""Real-axis membership on the negative-gain locus.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Complementary root locus",
    "family": "negative-gain-real-membership-w1b",
    "axis_a": "A5",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"negative gain": "K < 0 root locus"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Consider the negative gain root locus of $1+K\,\dfrac{s+1}{s(s+3)}=0$ with "
        r"$K<0$. True or false: the real point $s=-2$ lies on this negative gain locus. "
        r"Answer true or false.",
        (1, 3, -2),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p, point = params
    s = sp.Symbol("s")
    k = -(s * (s + p)) / (s + z)
    return bool(k.subs(s, point) < 0)


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    z, p, s = params
    # s is on the K < 0 locus iff the required gain K = -den/num is negative.
    k = -(s * (s + p)) / (s + z)
    assert numbers_match(1 + k * (s + z) / (s * (s + p)), 0.0, atol=1e-12, rtol=0)
    return bool(k < 0)
