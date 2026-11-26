"""Real branch through a triple root. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Real branch through a triple root",
    "family": "triple-stationary",
    "axis_a": "A5",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "Use the characteristic equation 1+L=0.",
    "distinct real poles": "Count real locations separately from algebraic multiplicities.",
}


def render(seed):
    n = Random(seed).randint(2, 5)
    center = n**3
    assert center > 1
    return (
        f"For normalized continuous-time unity negative feedback let "
        f"$L(s)=K/[s(s^2+{3 * n}s+{3 * n * n})]$. Compare the distinct real poles of the "
        f"closed loop at $K={center - 1}$ and $K={center + 1}$. A stationary root-locus point "
        f"occurs at $s=-{n}$ for $K={center}$. Does the number of distinct real poles "
        "decrease between the first and second gain? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    base = (s + n) ** 3
    assert sp.diff(base, s).subs(s, -n) == 0
    # Shift by n: the two equations reduce to w^3=+1 and w^3=-1.
    before = sp.Poly(base - 1, s).count_roots(-sp.oo, sp.oo)
    after = sp.Poly(base + 1, s).count_roots(-sp.oo, sp.oo)
    return bool(after < before)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    counts = []
    for k in (n**3 - 1, n**3 + 1):
        poles = np.roots([1, 3 * n, 3 * n * n, k])
        counts.append(sum(numbers_match(p.imag, 0, atol=1e-7, rtol=0) for p in poles))
    return bool(counts[1] < counts[0])
