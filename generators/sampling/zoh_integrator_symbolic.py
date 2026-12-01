"""Zero-order-hold equivalent of an integrator or double integrator, symbolic in K and T.

Conventions: config/conventions.md.

G(z) = (1 - z^{-1}) Z{G(s)/s}: K/s -> K T/(z - 1); K/s^2 -> K T^2 (z + 1)/(2 (z - 1)^2).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Zero-order-hold equivalents",
    "family": "zoh-integrator-equivalent-symbolic",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"zero-order hold": "zero-order hold"}


def render(seed):
    assert isinstance(seed, int)
    double = Random(seed).randrange(2) == 1
    plant = "\\dfrac{K}{s^{2}}" if double else "\\dfrac{K}{s}"
    prompt = (
        f"The plant $P(s)={plant}$ is driven through a zero-order hold, and its output is sampled "
        "every $T$ seconds by a sampler synchronized with the hold. Give the pulse transfer "
        "function $P(z)$ from the hold input sequence to the sampled output as a simplified "
        "expression in $z$, $K$ and $T$."
    )
    return prompt, double


def solve_symbolic(double):
    import sympy as sp

    z, k, t, q = sp.symbols("z K T q", positive=True)
    # Step invariance: the sampled step response of P is K k T (integrator) or K (k T)^2 / 2
    # (double integrator). With q = 1/z, sum_k q^k = 1/(1-q), sum_k k q^k = q d/dq of that,
    # and sum_k k^2 q^k = q d/dq again; then multiply by (1 - 1/z).
    s0 = 1 / (1 - q)
    s1 = q * sp.diff(s0, q)
    s2 = q * sp.diff(s1, q)
    step_z = (k * t**2 / 2 * s2 if double else k * t * s1).subs(q, 1 / z)
    return sp.factor(sp.simplify((1 - 1 / z) * step_z))


def solve_numeric(double):
    import numpy as np
    import sympy as sp
    from scipy.signal import cont2discrete, ss2tf

    from verify._lib.answer import numbers_match

    z, k, t = sp.symbols("z K T", positive=True)
    expr = k * t**2 * (z + 1) / (2 * (z - 1) ** 2) if double else k * t / (z - 1)
    for kv, tv in ((2.0, 0.1), (0.5, 0.7)):
        if double:
            a, b = np.array([[0.0, 1.0], [0.0, 0.0]]), np.array([[0.0], [kv]])
            c = np.array([[1.0, 0.0]])
        else:
            a, b, c = np.zeros((1, 1)), np.array([[kv]]), np.eye(1)
        ad, bd, cd, dd, _ = cont2discrete((a, b, c, np.zeros((1, 1))), tv, method="zoh")
        num, den = ss2tf(ad, bd, cd, dd)
        zv = 1.7
        val = np.polyval(num[0], zv) / np.polyval(den, zv)
        assert numbers_match(float(expr.subs({z: zv, k: kv, t: tv})), float(val), rtol=1e-10,
                             atol=0)
    return sp.factor(expr)
