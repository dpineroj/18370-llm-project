"""True/false: is an interconnection of two BIBO-stable systems necessarily BIBO stable?

Conventions: config/conventions.md.

Series (G1 G2) and parallel (G1 + G2) connections of stable rational systems are stable (true);
negative feedback G1/(1 + G1 G2) need not be (false: G1 = 10/(s+1)^2, G2 = 1/(s+1) gives
(s+1)^3 + 10 with right-half-plane roots).
"""

META = {
    "target_section": "q2",
    "topic": "Stability of interconnections",
    "family": "interconnection-stability-claims",
    "axis_a": "A2",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"BIBO stable": "BIBO stable"}

KINDS = (
    ("series", "the series connection $G_{1}(s)G_{2}(s)$"),
    ("parallel", "the parallel connection $G_{1}(s)+G_{2}(s)$"),
    ("feedback", "the negative feedback connection $\\dfrac{G_{1}(s)}{1+G_{1}(s)G_{2}(s)}$"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = KINDS[seed % len(KINDS)]
    prompt = (
        "Claim: if $G_{1}(s)$ and $G_{2}(s)$ are proper rational transfer functions that are both "
        f"BIBO stable, then {text} is also BIBO stable. Is the claim true or false? Answer true "
        "or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s = sp.Symbol("s")
    if key in ("series", "parallel"):
        # Poles of G1 G2 and G1 + G2 are among the poles of G1 and G2 (no new poles).
        g1, g2 = 1 / (s + 1), 1 / (s + 2)
        combo = g1 * g2 if key == "series" else g1 + g2
        _, den = sp.fraction(sp.cancel(combo))
        return all(sp.re(r) < 0 for r in sp.Poly(den, s).all_roots())
    g1, g2 = 10 / (s + 1) ** 2, 1 / (s + 1)
    _, den = sp.fraction(sp.cancel(g1 / (1 + g1 * g2)))
    return all(sp.re(r) < 0 for r in sp.Poly(den, s).all_roots())


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    rng = np.random.default_rng(3)
    # Independent route: random search over stable first/second-order pairs for a counterexample.
    for _ in range(4000):
        p1, p2 = rng.uniform(0.1, 5, 2), rng.uniform(0.1, 5, 2)
        k1, k2 = rng.uniform(0.1, 30), rng.uniform(0.1, 30)
        n1, d1 = np.array([k1]), np.poly(-p1)
        n2, d2 = np.array([k2]), np.poly(-p2)
        if key == "series":
            den = np.polymul(d1, d2)
        elif key == "parallel":
            den = np.polymul(d1, d2)
        else:
            den = np.polyadd(np.polymul(d1, d2), np.polymul(n1, n2))
        if np.max(np.roots(den).real) >= 0:
            assert numbers_match(float(key == "feedback"), 1.0, rtol=0, atol=0)
            return False
    return True
