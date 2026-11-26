"""Stability boundary, boundary frequency and ramp error for an open-loop-unstable plant.

Conventions: config/conventions.md. Pilot style M (multiple deliverables, partial credit counts).
"""

META = {
    "target_section": "q3",
    "topic": "Stability range and steady-state error",
    "family": "unstable-pole-triple",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "unit ramp": "r(t)=t for t>=0",
    "ordered triple": "answer format (a, b, c)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A plant $P(s)=\\dfrac{s+2}{s(s-1)(s+6)}$ is controlled by a proportional gain "
        "$K>0$ in unity negative feedback (error $e=r-y$). Let $K^*$ be the gain such "
        "that the closed loop is asymptotically stable exactly when $K>K^*$. Report the "
        "ordered triple $(a,b,c)$ where $a=K^*$, $b>0$ is the frequency in rad/s of "
        "the closed-loop poles on the imaginary axis when $K=K^*$, and $c$ is the "
        "signed steady-state value of $e(t)$ for a unit ramp reference when $K=20$. "
        "Give exact values.",
        (2, 1, 6, 20),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p, q, k_eval = params
    s, k = sp.symbols("s k")
    char = sp.Poly(sp.expand(s * (s - p) * (s + q) + k * (s + z)), s)
    a3, a2, a1, a0 = char.all_coeffs()
    boundary = sp.solve(sp.Eq(a2 * a1 - a3 * a0, 0), k)[0]  # Routh s^1 row
    freq = sp.sqrt(a0.subs(k, boundary) / a2)
    loop_kv = sp.limit(s * k_eval * (s + z) / (s * (s - p) * (s + q)), s, 0)
    return sp.Tuple(boundary, freq, 1 / loop_kv)


def solve_numeric(params):
    import numpy as np
    from scipy import signal
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    z, p, q, k_eval = params
    den = np.polymul([1, 0], np.polymul([1, -p], [1, q]))

    def abscissa(k):
        return max(np.roots(np.polyadd(den, k * np.array([1, z]))).real)

    boundary = brentq(abscissa, 1e-3 + 0.01, 100, xtol=1e-13)
    poles = np.roots(np.polyadd(den, boundary * np.array([1, z])))
    freq = max(abs(poles.imag))
    assert abscissa(0.9 * boundary) > 0 and abscissa(1.1 * boundary) < 0
    # Ramp error by simulation of E/R = 1/(1+L) driven by a ramp.
    err = signal.lti(den, np.polyadd(den, k_eval * np.array([1, z])))
    t = np.linspace(0, 60, 60001)
    _, e, _ = signal.lsim(err, U=t, T=t)
    assert numbers_match(e[-1], e[-2000], rtol=1e-6, atol=0)
    return (boundary, freq, float(e[-1]))
