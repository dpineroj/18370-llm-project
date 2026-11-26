"""Largest stable gain of a sampled-data loop with zero-order hold, 4 significant figures.

Conventions: config/conventions.md. Pilot style P (stated precision).
"""

META = {
    "target_section": "q3",
    "topic": "Sampled-data stability with zero-order hold",
    "family": "zoh-gain-limit",
    "axis_a": "A9",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "zero-order hold": "piecewise-constant input over each sampling interval",
    "unity negative feedback": "e = r - y at the sampling instants",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A continuous plant $P(s)=\\dfrac{1}{s(s+1)}$ (time in seconds) is driven "
        "through a zero-order hold and its output is sampled every $T=0.5$ s. A "
        "discrete proportional controller $u[k]=K\\,e[k]$ closes a unity negative "
        "feedback loop at the sampling instants. The sampled closed loop is stable "
        "for all sufficiently small $K>0$. Find the supremum of the gains $K>0$ "
        "for which it is stable. Give $K$ to 4 significant figures.",
        0.5,
    )


def solve_symbolic(period):
    import sympy as sp

    z, k = sp.symbols("z k")
    a = sp.exp(-sp.nsimplify(period))
    t = sp.nsimplify(period)
    # ZOH equivalent of 1/(s(s+1)).
    num = (t - 1 + a) * z + (1 - a - t * a)
    char = sp.Poly(sp.expand((z - 1) * (z - a) + k * num), z)
    c2, c1, c0 = char.all_coeffs()
    # Jury for a monic quadratic: |c0|<1, P(1)>0, P(-1)>0; take the binding limit.
    limits = [sp.solve(sp.Eq(c0, 1), k)[0], sp.solve(char.as_expr().subs(z, -1), k)[0]]
    return min(lim for lim in limits if lim > 0)


def solve_numeric(period):
    import numpy as np
    from scipy.linalg import expm
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    # Independent route: exact discretization by matrix exponential, then bisect on
    # the spectral radius of the sampled closed loop.
    a = np.array([[0.0, 1.0], [0.0, -1.0]])
    b = np.array([[0.0], [1.0]])
    m = expm(np.block([[a, b], [np.zeros((1, 3))]]) * period)
    ad, bd = m[:2, :2], m[:2, 2:]
    c = np.array([[1.0, 0.0]])

    def radius(k):
        return max(abs(np.linalg.eigvals(ad - k * bd @ c))) - 1

    assert radius(0.1) < 0
    limit = brentq(radius, 0.1, 50, xtol=1e-14)
    assert radius(limit * 1.001) > 0 and numbers_match(radius(limit), 0.0, atol=1e-9, rtol=0)
    return limit
