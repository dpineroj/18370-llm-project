"""Steady-state error of a type-2 loop to a parabolic input.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Steady-state error",
    "family": "parabolic-error-type-two-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "e = r - y", "parabolic": "r(t) = t^2/2 for t >= 0"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A stable unity negative feedback loop has $L(s)=\dfrac{10(s+1)}{s^2(s+5)}$. The "
        r"reference is the parabolic input $r(t)=t^2/2$. Give the exact steady-state value of "
        r"the error $e=r-y$.",
        (10, 1, 5),
    )


@__import__("functools").lru_cache(maxsize=None)
def solve_symbolic(params):
    import sympy as sp

    k, z, p = params
    s = sp.Symbol("s")
    loop = k * (s + z) / (s**2 * (s + p))
    return sp.limit(s * (1 / (1 + loop)) / s**3, s, 0)


@__import__("functools").lru_cache(maxsize=None)
def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    k, z, p = params
    # Error to r = t^2/2 is E = R/(1+L) with R = 1/s^3: simulate E/R driven by t^2/2.
    num = np.poly([0, 0, -p])
    den = np.polyadd(num, k * np.array([0, 0, 1, z]))
    t = np.linspace(0, 80, 160001)
    _, e, _ = signal.lsim((num, den), U=t**2 / 2, T=t)
    assert max(np.roots(den).real) < 0  # stable, so the error settles
    assert numbers_match(e[-1], e[-4000], atol=1e-7, rtol=0)
    return round(float(e[-1]), 6)
