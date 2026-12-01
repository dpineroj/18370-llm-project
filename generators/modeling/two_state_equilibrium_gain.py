"""Small-signal DC gain of a two-state nonlinear system about a stated equilibrium.

Conventions: config/conventions.md (linearization about the stated equilibrium; small-signal DC
gain of the linearized model from delta u to delta y).

System: x1' = -a x1 + x2^2 - b u, x2' = x1 x2 - c x2 + d, y = x1 - x2, at the stated
equilibrium (x1*, x2*, u*). Jacobian A = [[-a, 2 x2*], [x2*, x1* - c]], B = [-b, 0]^T,
C = [1, -1]; the gain is -C A^{-1} B. Every entry carries a sign that a slip can flip.

Slip guards applied in render(seed): the linearization is asymptotically stable (so the DC gain
is the steady-state change); the gain differs by more than 5 percent from the values given by
the common slips (dropping the factor 2 in 2 x2*, using y = x1 + x2, flipping the sign of B);
the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Linearization of a two-state system",
    "family": "two-state-equilibrium-dc-gain",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
    "sig_figs": 4,
}
CONVENTIONS = {
    "small-signal DC gain": "small-signal DC gain",
    "4 significant figures": "4 significant figures",
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def _gain(a, b, c, x1, x2, two=2, out=-1, bsign=-1):
    a11, a12, a21, a22 = -a, two * x2, x2, x1 - c
    det = a11 * a22 - a12 * a21
    if det == 0:
        return None, (a11 + a22, det)
    # -C A^{-1} B with B = [bsign*b, 0]: A^{-1} first column = [a22, -a21]/det.
    v1, v2 = a22 / det * bsign * b, -a21 / det * bsign * b
    return -(v1 + out * v2), (a11 + a22, det)


def _signed(x):
    x = Fraction(x)
    return f"+{_dec(x)}" if x >= 0 else f"-{_dec(-x)}"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a = Fraction(rng.choice(["1", "2", "3", "4"]))
        b = Fraction(rng.choice(["1", "2", "3"]))
        c = Fraction(rng.choice(["2", "3", "4", "5"]))
        x1 = Fraction(rng.choice(["-1", "1", "2", "0.5"]))
        x2 = Fraction(rng.choice(["-2", "-1", "1", "2", "1.5"]))
        g, (tr, det) = _gain(a, b, c, x1, x2)
        if g is None or tr >= 0 or det <= 0 or g == 0:
            continue
        slips = [_gain(a, b, c, x1, x2, two=1)[0], _gain(a, b, c, x1, x2, out=1)[0],
                 _gain(a, b, c, x1, x2, bsign=1)[0]]
        if any(s is not None and abs(s - g) < 0.05 * abs(g) for s in slips):
            continue
        if g.denominator in (1, 2, 4, 5) or not _rounding_safe(float(g)):
            continue
        break
    d = -x2 * (x1 - c)
    u = (-a * x1 + x2 * x2) / b
    prompt = (
        "A nonlinear system with states $x_{1},x_{2}$, input $u$ and output $y$ obeys\n"
        "$$\n"
        f"\\dot x_{{1}}=-{_dec(a)}x_{{1}}+x_{{2}}^{{2}}-{_dec(b)}u,\\qquad "
        f"\\dot x_{{2}}=x_{{1}}x_{{2}}-{_dec(c)}x_{{2}}{_signed(d)},\\qquad y=x_{{1}}-x_{{2}}\n"
        "$$\n"
        f"It has an equilibrium at $x_{{1}}^{{*}}={_dec(x1)}$, $x_{{2}}^{{*}}={_dec(x2)}$ with "
        f"constant input $u^{{*}}={_dec(u)}$. Linearize the system about this equilibrium and "
        "find the small-signal DC gain $\\delta y/\\delta u$ of the linearized model (the "
        "steady-state change in $y$ per unit small constant change in $u$). Give it as a single "
        "number to 4 significant figures."
    )
    return prompt, tuple(str(v) for v in (a, b, c, x1, x2, d, u))


def solve_symbolic(params):
    import sympy as sp

    a, b, c, x1s, x2s, d, u0 = (sp.Rational(v) for v in params)
    x1, x2, u = sp.symbols("x1 x2 u")
    f = sp.Matrix([-a * x1 + x2**2 - b * u, x1 * x2 - c * x2 + d])
    point = {x1: x1s, x2: x2s, u: u0}
    assert f.subs(point) == sp.zeros(2, 1)
    jac_a = f.jacobian([x1, x2]).subs(point)
    jac_b = f.jacobian([u]).subs(point)
    out = sp.Matrix([[1, -1]])
    return (-out * jac_a.inv() * jac_b)[0]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import fsolve

    from verify._lib.answer import numbers_match

    a, b, c, x1s, x2s, d, u0 = (float(Fraction(v)) for v in params)

    def field(x, u):
        return [-a * x[0] + x[1] ** 2 - b * u, x[0] * x[1] - c * x[1] + d]

    # Independent route: re-find the equilibrium numerically, take complex-step Jacobians of
    # the vector field (exact to machine precision), then solve A v = -B with numpy.
    x = fsolve(field, [x1s + 1e-3, x2s - 1e-3], args=(u0,), xtol=1e-15)
    assert numbers_match(float(np.max(np.abs(x - [x1s, x2s]))), 0.0, rtol=0, atol=1e-10)
    h = 1e-30
    jac = np.empty((2, 2))
    for j in range(2):
        xc = np.array(x, dtype=complex)
        xc[j] += 1j * h
        jac[:, j] = np.imag(field(xc, u0)) / h
    jb = np.imag(field(np.array(x, dtype=complex), complex(u0, h))) / h
    v = np.linalg.solve(jac, -jb)
    return float(v[0] - v[1])
