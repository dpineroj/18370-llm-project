"""Stability boundary and crossing frequency, with irrelevant but true context first (v2).

Replaces stability.arm_boundary_distractor (q3 d062, rejected: its claim that the motor's
open-loop step response settles in 3 s sat inconsistently with the unstable arm model).

Conventions: config/conventions.md. Pilot style D (distractor preamble, decisive data mid-question).
"""

META = {
    "target_section": "q3",
    "topic": "Routh-Hurwitz stability range",
    "family": "arm-boundary-distractor-v2",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A lab robot arm is driven by a brushed DC motor with armature resistance "
        r"$2\,\Omega$, armature inductance $5$ mH and a $2048$-count encoder; the "
        r"amplifier saturates at $24$ V and the shaft bearings are rated for "
        r"$10^4$ hours. None of these numbers enter the model below. "
        r"For small motions about the vertical the arm is open-loop unstable, and "
        r"the plant from motor command to arm angle is "
        r"$P(s)=\dfrac{s+1}{s(s-2)(s+4)}$. A proportional gain $K>0$ closes a unity "
        r"negative feedback loop. A trial at $K=4$ was observed to be unstable. "
        r"Let $K^*$ be the gain such that the closed loop is asymptotically stable "
        r"exactly when $K>K^*$. Report the ordered pair $(a,b)$ with $a=K^*$ and "
        r"$b>0$ the frequency in rad/s of the closed-loop poles on the imaginary "
        r"axis when $K=K^*$. Give exact values.",
        (1, 2, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p, q = params
    s, k = sp.symbols("s k")
    a3, a2, a1, a0 = sp.Poly(sp.expand(s * (s - p) * (s + q) + k * (s + z)), s).all_coeffs()
    boundary = sp.solve(sp.Eq(a2 * a1, a3 * a0), k)[0]
    return sp.Tuple(boundary, sp.sqrt(a0.subs(k, boundary) / a2))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    z, p, q = params
    den = np.poly([0, p, -q])

    def abscissa(k):
        return max(np.roots(np.polyadd(den, k * np.array([1, z]))).real)

    assert abscissa(4) > 0  # the stated unstable trial is consistent
    boundary = brentq(abscissa, 1, 100, xtol=1e-13)
    freq = max(np.roots(np.polyadd(den, boundary * np.array([1, z]))).imag)
    assert numbers_match(abscissa(boundary), 0.0, atol=1e-7, rtol=0)
    return (boundary, freq)
