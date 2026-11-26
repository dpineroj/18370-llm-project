"""Phase margin of a third-order type-1 loop, to 4 significant figures.

Conventions: config/conventions.md. Pilot style P (stated precision, no closed form).
"""

META = {
    "target_section": "q3",
    "topic": "Phase margin",
    "family": "cubic-loop-phase-margin",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "phase margin": "180 deg plus the loop phase at the gain crossover",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A unity negative feedback loop has loop transfer function "
        "$L(s)=\\dfrac{10}{s(s+1)(s+5)}$ with time in seconds. It has a single gain "
        "crossover frequency $\\omega_c$ where $|L(j\\omega_c)|=1$. Define the phase "
        "margin as $180^\\circ+\\angle L(j\\omega_c)$ with the phase taken continuously "
        "from $-90^\\circ$ at low frequency. Give the phase margin in degrees to 4 "
        "significant figures.",
        (10, 1, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, b = params
    x = sp.Symbol("x", positive=True)  # x = w^2
    roots = [
        r for r in sp.Poly(x * (x + a**2) * (x + b**2) - k**2, x).nroots() if r.is_real and r > 0
    ]
    assert len(roots) == 1
    w = sp.sqrt(roots[0])
    return 90 - sp.deg(sp.atan(w / a) + sp.atan(w / b))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    k, a, b = params

    def loop(w):
        return k / (1j * w * (1j * w + a) * (1j * w + b))

    wc = brentq(lambda w: abs(loop(w)) - 1, 1e-3, 100, xtol=1e-15)
    grid = np.linspace(1e-4, wc, 100001)
    phase = np.unwrap(np.angle(loop(grid)))
    assert numbers_match(phase[0], -np.pi / 2, atol=1e-3, rtol=0)
    return 180 + np.degrees(phase[-1])
