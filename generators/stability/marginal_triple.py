"""Ultimate gain, ultimate frequency and DC gain at a stated gain for a cubic loop.

Conventions: config/conventions.md. Pilot style M (multiple deliverables).
"""

META = {
    "target_section": "q3",
    "topic": "Marginal stability and closed-loop DC gain",
    "family": "marginal-gain-triple",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "ordered triple": "answer format (a, b, c)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A loop $L(s)=\\dfrac{K}{(s+1)^2(s+3)}$ with $K>0$ is closed with unity "
        "negative feedback. Report the ordered triple $(K_u,\\omega_u,G_0)$ where "
        "$K_u$ is the gain at which closed-loop poles first reach the imaginary axis, "
        "$\\omega_u>0$ is their frequency in rad/s at that gain, and $G_0$ is the "
        "closed-loop DC gain $Y(0)/R(0)$ when $K=8$. Give exact values.",
        ((1, 2), (3, 1), 8),
    )


def solve_symbolic(params):
    import sympy as sp

    (p1, m1), (p2, m2), k_eval = params
    s, k = sp.symbols("s k")
    den = sp.expand((s + p1) ** m1 * (s + p2) ** m2)
    a3, a2, a1, a0 = sp.Poly(den + k, s).all_coeffs()
    ku = sp.solve(sp.Eq(a2 * a1, a3 * a0), k)[0]
    wu = sp.sqrt(a1 / a3)
    g0 = sp.Rational(k_eval) / (den.subs(s, 0) + k_eval)
    return sp.Tuple(ku, wu, g0)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    (p1, m1), (p2, m2), k_eval = params
    den = np.polymul(np.poly([-p1] * m1), np.poly([-p2] * m2))

    def abscissa(k):
        return max(np.roots(np.polyadd(den, [0, 0, 0, k])).real)

    ku = brentq(abscissa, 1e-3, 1e3, xtol=1e-12)
    wu = max(np.roots(np.polyadd(den, [0, 0, 0, ku])).imag)
    closed = np.polyadd(den, [0, 0, 0, k_eval])
    g0 = k_eval / closed[-1]
    assert numbers_match(
        abs(np.polyval(np.polyadd(den, [0, 0, 0, ku]), 1j * wu)), 0.0, atol=1e-6, rtol=0
    )
    return (ku, wu, g0)
