"""BIBO stability of u -> y when an unstable mode may be uncontrollable (hidden).

Conventions: config/conventions.md.

xdot1 = -p x1 + c x2 + b1 u, xdot2 = lam x2 + b2 u, y = x1. If b2 = 0 the mode lam is not
excited by u (from rest), G = b1/(s + p) and the map is BIBO stable even for lam > 0. If b2 != 0
and c != 0 the pole lam appears in G: not BIBO stable when lam > 0.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "BIBO versus internal stability",
    "family": "bibo-vs-internal-decision",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"starts at rest": "starts at rest"}


def _lin(c, var, first=False):
    if c == 0:
        return ""
    mag = "" if abs(c) == 1 else str(abs(c))
    return ("-" if c < 0 else ("" if first else "+")) + mag + var


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    p, c, lam = rng.choice([1, 2, 3]), rng.choice([1, 2, -1]), rng.choice([1, 2, 3])
    b1 = rng.choice([1, 2])
    b2 = 0 if seed % 2 == 0 else rng.choice([1, -1, 2])
    eq1 = f"\\dot x_{{1}}={_lin(-p, 'x_{1}', True)}{_lin(c, 'x_{2}')}{_lin(b1, 'u')}"
    eq2 = f"\\dot x_{{2}}={_lin(lam, 'x_{2}', True)}{_lin(b2, 'u')}"
    prompt = (
        f"The system ${eq1}$, ${eq2}$, $y=x_{{1}}$ starts at rest. Is the map from the input $u$ "
        "to the output $y$ BIBO stable? Answer true or false."
    )
    return prompt, (p, c, lam, b1, b2)


def solve_symbolic(params):
    import sympy as sp

    p, c, lam, b1, b2 = params
    s = sp.Symbol("s")
    a = sp.Matrix([[-p, c], [0, lam]])
    g = sp.cancel((sp.Matrix([[1, 0]]) * (s * sp.eye(2) - a).inv() * sp.Matrix([b1, b2]))[0])
    _, den = sp.fraction(g)
    return all(sp.re(r) < 0 for r in sp.Poly(den, s).all_roots())


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    p, c, lam, b1, b2 = params

    def rhs(t, x):
        u = np.sign(np.sin(t))  # bounded input
        return [-p * x[0] + c * x[1] + b1 * u, lam * x[1] + b2 * u]

    sol = solve_ivp(rhs, (0, 20), [0.0, 0.0], max_step=0.01, rtol=1e-9, atol=1e-12)
    peak = float(np.max(np.abs(sol.y[0])))
    assert numbers_match(float(np.isfinite(peak)), 1.0, rtol=0, atol=0)
    return peak < 10.0
