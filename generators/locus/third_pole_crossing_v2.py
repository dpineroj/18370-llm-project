"""Imaginary-axis crossing gain and frequency of a root locus, with distractor context (v2).

Replaces locus.third_pole_crossing (q3 d065, rejected: "a 0.2 s rate limit" was
dimensionally odd context).

Conventions: config/conventions.md. Pilot style D (distractor preamble, decisive data mid-question).
"""

META = {
    "target_section": "q3",
    "topic": "Root locus imaginary-axis crossing",
    "family": "third-pole-crossing-distractor-v2",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "positive gain": "K > 0 root locus",
    "unity negative feedback": "1 + K L(s) = 0",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A pump-speed loop was first designed with a lead compensator that gave "
        r"$45^\circ$ phase margin at $3$ rad/s; that compensator was removed, and "
        r"the plant's actuator also has a speed rate limit of $50$ rpm per second "
        r"that is never reached in small-signal operation. With only a positive gain $K$ in unity "
        r"negative feedback, the root locus is that of $1+K\,L(s)=0$ with "
        r"$L(s)=\dfrac{1}{s(s+3)(s+6)}$. As $K$ increases from zero, two branches "
        r"cross into the right half-plane. Report the ordered pair $(a,b)$ with "
        r"$a$ the gain at which they cross the imaginary axis and $b>0$ the "
        r"crossing frequency in rad/s. Give exact values.",
        (3, 6),
    )


def solve_symbolic(params):
    import sympy as sp

    p1, p2 = params
    s, k = sp.symbols("s k")
    a3, a2, a1, a0 = sp.Poly(sp.expand(s * (s + p1) * (s + p2)) + k, s).all_coeffs()
    gain = sp.solve(sp.Eq(a2 * a1, a3 * k), k)[0]
    return sp.Tuple(gain, sp.sqrt(a1 / a3))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    p1, p2 = params

    # Independent route: phase crossover of L(jw) where Im = 0, gain = 1/|L|.
    def loop(w):
        return 1 / (1j * w * (1j * w + p1) * (1j * w + p2))

    w = brentq(lambda x: loop(x).imag, 0.1, 50, xtol=1e-15)
    gain = -1 / loop(w).real
    roots = np.roots(np.polyadd(np.poly([0, -p1, -p2]), [0, 0, 0, gain]))
    assert numbers_match(min(abs(roots - 1j * w)), 0.0, atol=1e-6, rtol=0)
    return (gain, w)
