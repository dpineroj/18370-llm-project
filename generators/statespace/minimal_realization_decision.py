"""Decide whether a diagonal two-state realization is minimal.

Conventions: config/conventions.md.

xdot_i = -p_i x_i + b_i u, y = c1 x1 + c2 x2. Minimal iff controllable and observable: all b_i, c_i
nonzero and p1 != p2 (a repeated eigenvalue with a single input is uncontrollable).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Minimal realizations",
    "family": "diagonal-realization-minimality-decision",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"minimal": "minimal"}


def _lin(c, var):
    if c == 0:
        return ""
    mag = "" if abs(c) == 1 else str(abs(c))
    return f"{'-' if c < 0 else '+'}{mag}{var}"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind = seed % 3
    p1 = rng.choice([1, 2, 3])
    p2 = p1 if kind == 2 else rng.choice([q for q in (1, 2, 3, 4, 5) if q != p1])
    b = [rng.choice([1, 2, -1, 3]), rng.choice([1, 2, -1, 3])]
    c = [rng.choice([1, -1, 2]), rng.choice([1, -1, 3])]
    if kind == 1:
        (b if rng.randrange(2) else c)[rng.randrange(2)] = 0
    eq1 = f"\\dot x_{{1}}={_lin(-p1, 'x_{1}')}{_lin(b[0], 'u')}"
    eq2 = f"\\dot x_{{2}}={_lin(-p2, 'x_{2}')}{_lin(b[1], 'u')}"
    out = (_lin(c[0], "x_{1}") + _lin(c[1], "x_{2}")).lstrip("+")
    prompt = (
        f"The two-state model ${eq1}$, ${eq2}$, $y={out}$ has scalar input $u$ and scalar output "
        "$y$. Is this realization minimal (both controllable and observable)? Answer true or false."
    )
    return prompt, (p1, p2, tuple(b), tuple(c))


def solve_symbolic(params):
    import sympy as sp

    p1, p2, b, c = params
    a = sp.diag(-p1, -p2)
    bm, cm = sp.Matrix(b), sp.Matrix([c])
    ctrb = bm.row_join(a * bm)
    obsv = cm.col_join(cm * a)
    return ctrb.rank() == 2 and obsv.rank() == 2


def solve_numeric(params):
    import numpy as np
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    p1, p2, b, c = params
    num, den = ss2tf(np.diag([-p1, -p2]).astype(float), np.array(b, float).reshape(2, 1),
                     np.array(c, float).reshape(1, 2), np.zeros((1, 1)))
    num = np.trim_zeros(np.where(np.abs(num[0]) < 1e-12, 0.0, num[0]), "f")
    # A two-state SISO realization is minimal iff its transfer function keeps both poles:
    # the numerator has degree <= 1 and must vanish at neither pole.
    poles = np.roots(den)
    cancels = [abs(np.polyval(num, p)) < 1e-6 for p in poles] if num.size else [True]
    distinct = abs(poles[0] - poles[1]) > 1e-6
    assert numbers_match(float(len(poles)), 2.0, rtol=0, atol=0)
    return bool(distinct and not any(cancels))
