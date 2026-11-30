"""Imaginary-axis crossing gain and frequency for a triple integrator with a double zero.

Conventions: config/conventions.md. Graphical-reasoning pilot (root-locus geometry).
"""

META = {
    "target_section": "q3",
    "topic": "Root locus imaginary-axis crossing",
    "family": "triple-integrator-crossing-graphical",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "positive gain": "K > 0 root locus",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Consider the positive gain root locus of $1+K\,\dfrac{(s+1)^2}{s^3(s+10)}=0$, "
        r"$K>0$. For small $K$ some closed-loop poles lie in the right half-plane, and the "
        r"closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered "
        r"pair $(a,b)$ with $a=K^*$ and $b>0$ the frequency in rad/s at which branches "
        r"cross the imaginary axis when $K=K^*$. Give exact values.",
        ((1, 2), (0, 3), (10, 1)),
    )


def solve_symbolic(params):
    import sympy as sp

    (z, mz), (p0, m0), (p1, m1) = params
    s = sp.Symbol("s")
    k = sp.Symbol("k", real=True)
    w = sp.Symbol("w", positive=True)
    char = sp.expand((s + p0) ** m0 * (s + p1) ** m1 + k * (s + z) ** mz)
    on_axis = sp.expand(char.subs(s, sp.I * w))
    k_of_w = sp.solve(sp.im(on_axis), k)[0]  # imaginary part is linear in k
    ws = [
        r
        for r in sp.solve(sp.numer(sp.together(sp.re(on_axis).subs(k, k_of_w))), w)
        if r.is_positive
    ]
    good = [(sp.simplify(k_of_w.subs(w, r)), r) for r in ws]
    good = [(kk, r) for kk, r in good if kk.is_positive]
    assert len(good) == 1
    return sp.Tuple(sp.radsimp(good[0][0]), sp.radsimp(good[0][1]))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    (z, mz), (p0, m0), (p1, m1) = params
    den = np.poly([-p0] * m0 + [-p1] * m1)
    num = np.poly([-z] * mz)
    num = np.concatenate([np.zeros(len(den) - len(num)), num])

    def abscissa(k):
        return max(np.roots(den + k * num).real)

    assert abscissa(0.5) > 0 and abscissa(1e3) < 0
    kstar = brentq(abscissa, 0.5, 1e3, xtol=1e-13)
    wstar = max(np.roots(den + kstar * num).imag)
    assert numbers_match(abscissa(kstar), 0.0, atol=1e-6, rtol=0)
    return (kstar, wstar)
