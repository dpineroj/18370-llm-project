"""Decide whether the full Nyquist plot of a simple G(s) is a circle.

Conventions: config/conventions.md.

K/(s + a) maps the imaginary axis (a line) by a Mobius map to the circle with diameter [0, K/a]
(true). K/(s + a)^2 and K/((s + a)(s + b)) are not circles (false); (s - a)/(s + a) is the unit
circle (true).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Nyquist plot shapes",
    "family": "nyquist-circle-decision",
    "axis_a": "A6",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"Nyquist plot": "Nyquist plot"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind = seed % 4
    k, a, b = rng.choice([1, 2, 5]), rng.choice([1, 2, 3]), rng.choice([4, 5])
    g = {0: f"\\dfrac{{{k}}}{{s+{a}}}", 1: f"\\dfrac{{{k}}}{{(s+{a})^{{2}}}}",
         2: f"\\dfrac{{{k}}}{{(s+{a})(s+{b})}}", 3: f"\\dfrac{{s-{a}}}{{s+{a}}}"}[kind]
    prompt = (
        f"Is the Nyquist plot of $G(j\\omega)$, $-\\infty<\\omega<\\infty$, for $G(s)={g}$ a "
        "circle in the complex plane (apart from possibly one missing point)? Answer true or "
        "false."
    )
    return prompt, (kind, k, a, b)


def _g(params, s):
    kind, k, a, b = params
    return {0: k / (s + a), 1: k / (s + a) ** 2, 2: k / ((s + a) * (s + b)),
            3: (s - a) / (s + a)}[kind]


def solve_symbolic(params):
    import sympy as sp

    w = sp.Symbol("omega", real=True)
    g = sp.simplify(_g(params, sp.I * w))
    x, y = sp.re(g), sp.im(g)
    # A circle x^2 + y^2 + D x + E y + F = 0: fit through 3 points, test identically.
    d, e, f = sp.symbols("D E F")
    eqs = [(x**2 + y**2 + d * x + e * y + f).subs(w, wv) for wv in (0, 1, 3)]
    sol = sp.solve([sp.simplify(q) for q in eqs], (d, e, f), dict=True)
    if not sol:
        return False
    resid = sp.simplify((x**2 + y**2 + d * x + e * y + f).subs(sol[0]))
    return bool(resid == 0)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    w = np.linspace(-50, 50, 20001)
    g = _g(params, 1j * w)
    pts = np.column_stack([g.real, g.imag])
    # Algebraic circle fit, then max radial deviation.
    m = np.column_stack([pts[:, 0], pts[:, 1], np.ones(len(pts))])
    rhs = -(pts[:, 0] ** 2 + pts[:, 1] ** 2)
    coef, *_ = np.linalg.lstsq(m, rhs, rcond=None)
    cx, cy = -coef[0] / 2, -coef[1] / 2
    r = np.sqrt(cx**2 + cy**2 - coef[2])
    dev = float(np.max(np.abs(np.hypot(pts[:, 0] - cx, pts[:, 1] - cy) - r)))
    assert numbers_match(float(np.isfinite(dev)), 1.0, rtol=0, atol=0)
    return bool(dev < 1e-9 * max(r, 1.0))
