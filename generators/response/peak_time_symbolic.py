"""Time of the first peak (or first minimum after it) of an underdamped step response.

Conventions: config/conventions.md.

y = 1 - e^{-zeta wn t}(cos wd t + zeta/sqrt(1-zeta^2) sin wd t); y' is proportional to
e^{-zeta wn t} sin wd t, so extrema are at t = n pi/wd: first peak pi/wd, first minimum 2 pi/wd.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Step-response extrema",
    "family": "peak-time-symbolic",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"0<\\zeta<1": "0<\\zeta<1"}


def render(seed):
    assert isinstance(seed, int)
    second = Random(seed).randrange(2) == 1
    ask = ("the time of the first local minimum that follows the first peak" if second
           else "the time $t_{p}$ of the first peak")
    prompt = (
        "For the underdamped system $G(s)=\\dfrac{\\omega_{n}^{2}}{s^{2}+2\\zeta\\omega_{n}s+"
        "\\omega_{n}^{2}}$ with $0<\\zeta<1$ and $\\omega_{n}>0$, give "
        f"{ask} of the unit step response, as an expression in $\\zeta$ and $\\omega_{{n}}$."
    )
    return prompt, second


def solve_symbolic(second):
    import sympy as sp

    s, t = sp.symbols("s t", positive=True)
    zeta, wn = sp.symbols("zeta omega_n", positive=True)
    wd = wn * sp.sqrt(1 - zeta**2)
    # dy/dt is the impulse response wn^2/wd e^{-zeta wn t} sin(wd t); zeros at n pi / wd.
    imp = wn**2 / wd * sp.exp(-zeta * wn * t) * sp.sin(wd * t)
    n = 2 if second else 1
    tn = n * sp.pi / wd
    assert sp.simplify(imp.subs(t, tn)) == 0
    return sp.simplify(tn)


def solve_numeric(second):
    import numpy as np
    import sympy as sp
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    zeta, wn = sp.symbols("zeta omega_n", positive=True)
    n = 2 if second else 1
    expr = n * sp.pi / (wn * sp.sqrt(1 - zeta**2))
    for zv, wv in ((0.3, 2.0), (0.6, 5.0)):
        t = np.linspace(0, 4 * np.pi / (wv * np.sqrt(1 - zv**2)), 400001)
        _, y = step(([wv**2], [1, 2 * zv * wv, wv**2]), T=t)
        dy = np.diff(y)
        turns = np.nonzero(np.sign(dy[:-1]) != np.sign(dy[1:]))[0]
        assert numbers_match(float(t[turns[n - 1] + 1]),
                             float(expr.subs({zeta: zv, wn: wv})), rtol=1e-4, atol=0)
    return sp.simplify(expr)
