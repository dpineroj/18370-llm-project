"""Infimum of the ramp error of K/(s(s+p)(s+q)) over the stabilizing gains.

Conventions: config/conventions.md.

Routh: stable iff 0 < K < p q (p + q). e_ramp = 1/Kv = p q/K decreases in K, so the infimum
over the stable range is 1/(p + q) (not attained).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Steady-state accuracy versus stability",
    "family": "ramp-error-stability-infimum",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"infimum": "infimum"}


def render(seed):
    assert isinstance(seed, int)
    p, q = sorted(Random(seed).sample([1, 2, 3, 4, 5, 10], 2))
    prompt = (
        f"For the unity-feedback loop $L(s)=\\dfrac{{K}}{{s(s+{p})(s+{q})}}$, what is the "
        "infimum of the steady-state error to a unit ramp reference over all gains $K>0$ that "
        "keep the closed loop stable? Give the exact value."
    )
    return prompt, (p, q)


def solve_symbolic(params):
    import sympy as sp

    p, q = params
    s, k = sp.symbols("s K", positive=True)
    c = sp.Poly(s * (s + p) * (s + q) + k, s).all_coeffs()
    kmax = sp.solve(sp.Eq(c[1] * c[2] - c[0] * c[3], 0), k)[0]
    err = sp.limit(1 / (s * k / (s * (s + p) * (s + q))), s, 0)
    return sp.simplify(err.subs(k, kmax))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    p, q = params
    ks = np.linspace(0.01, 2 * p * q * (p + q), 20001)
    stable = [k for k in ks if max(np.roots([1, p + q, p * q, k]).real) < 0]
    kmax = max(stable)
    assert numbers_match(kmax, p * q * (p + q), rtol=2e-4, atol=0)
    return sp.Rational(p * q, p * q * (p + q))
