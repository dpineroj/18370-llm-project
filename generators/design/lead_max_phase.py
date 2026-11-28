"""Maximum phase lead of a lead network, in degrees.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Lead compensator phase",
    "family": "lead-max-phase-angle",
    "axis_a": "A8",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {"4 significant figures": "rounded answer", "phase lead": "phase of C(j omega)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A lead compensator is $C(s)=\dfrac{s+1}{s+9}$. Its phase lead is the phase of "
        r"$C(j\omega)$ for $\omega>0$. Give the maximum phase lead in degrees to 4 significant "
        r"figures.",
        (1, 9),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p = params
    return sp.deg(sp.asin(sp.Rational(p - z, p + z)))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import minimize_scalar

    from verify._lib.answer import numbers_match

    z, p = params

    def lead(w):
        return np.degrees(np.angle((1j * w + z) / (1j * w + p)))

    res = minimize_scalar(
        lambda w: -lead(w), bounds=(0.01, 100), method="bounded", options={"xatol": 1e-12}
    )
    assert numbers_match(res.x, np.sqrt(z * p), atol=1e-5, rtol=0)
    return -res.fun
