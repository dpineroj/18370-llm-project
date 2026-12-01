"""Count real-axis breakaway/break-in points of K(s+z)/(s(s+p)) or K/(s(s+p)).

Conventions: config/conventions.md.

z > p: break-away between -p and 0 plus break-in left of -z (2). z < p: the zero sits between the
poles and the whole locus stays real (0). No zero: one breakaway at -p/2 (1).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root-locus breakaway points",
    "family": "breakaway-count-classification",
    "axis_a": "A5",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
    "choices": ("0", "1", "2"),
}
CONVENTIONS = {"break-in": "break-in"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind = seed % 3
    p = rng.choice([1, 2, 4])
    z = {0: rng.choice([q for q in (3, 5, 6, 8) if q > p]),
         1: rng.choice([q for q in (0.5, 1, 1.5, 3) if q < p]), 2: None}[kind]
    loop = f"\\dfrac{{K}}{{s(s+{p})}}" if z is None else f"\\dfrac{{K(s+{z:g})}}{{s(s+{p})}}"
    prompt = (
        f"For the root locus of $L(s)={loop}$ with $K>0$, how many distinct breakaway or "
        "break-in points lie on the real axis? Answer with exactly one of: 0, 1, 2."
    )
    return prompt, (p, z)


def solve_symbolic(params):
    import sympy as sp

    p, z = params
    s = sp.Symbol("s")
    zs = sp.nsimplify(z) if z is not None else None
    kfun = -s * (s + p) / ((s + zs) if zs is not None else 1)
    cands = sp.solve(sp.diff(kfun, s), s)
    count = sum(1 for r in cands if r.is_real and kfun.subs(s, r) > 0)
    return str(count)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    p, z = params
    ks = np.geomspace(1e-4, 1e4, 20001)
    flips = 0
    prev = None
    for k in ks:
        den = np.polyadd([1.0, p, 0.0], k * np.array([1.0, z] if z is not None else [1.0]))
        cplx = bool(abs(np.roots(den).imag).max() > 1e-9)
        if prev is not None and cplx != prev:
            flips += 1
        prev = cplx
    assert numbers_match(float(flips <= 2), 1.0, rtol=0, atol=0)
    return str(flips)
