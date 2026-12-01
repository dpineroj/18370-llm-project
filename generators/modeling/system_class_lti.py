"""Classify a differential equation as LTI, linear time-varying, or nonlinear.

Conventions: config/conventions.md.

y'' + a(t) y' + b y = c u: linear time-invariant if every coefficient is constant, linear
time-varying if a coefficient depends explicitly on t, nonlinear if y, its derivatives or u
appear nonlinearly (products, powers, functions).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "System classification",
    "family": "system-class-lti-ltv-nonlinear",
    "axis_a": "A1",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D3",
    "choices": ("linear time-invariant", "linear time-varying", "nonlinear"),
}
CONVENTIONS = {"linear time-varying": "linear time-varying"}

FORMS = (
    ("\\ddot y+{a}\\dot y+{b}y={c}u", "linear time-invariant"),
    ("\\ddot y+{a}t\\,\\dot y+{b}y={c}u", "linear time-varying"),
    ("\\ddot y+{a}\\dot y+{b}y^{{2}}={c}u", "nonlinear"),
    ("\\ddot y+{a}\\dot y+{b}\\sin(t)\\,y={c}u", "linear time-varying"),
    ("\\ddot y+{a}y\\,\\dot y+{b}y={c}u", "nonlinear"),
    ("\\ddot y+{a}\\dot y+{b}y={c}u^{{2}}", "nonlinear"),
)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    form, _ = FORMS[seed % len(FORMS)]
    a, b, c = rng.choice([2, 3, 4]), rng.choice([1, 2, 5]), rng.choice([1, 3, 4])
    eq = form.format(a=a, b=b, c=c)
    prompt = (
        f"Classify the system ${eq}$ (input $u$, output $y$) as linear time-invariant, linear "
        "time-varying, or nonlinear. Answer with exactly one of: linear time-invariant, linear "
        "time-varying, nonlinear."
    )
    return prompt, (seed % len(FORMS), a, b, c)


def _residual(idx, a, b, c):
    import sympy as sp

    t = sp.Symbol("t")
    y, u = sp.Function("y")(t), sp.Function("u")(t)
    lhs = [y.diff(t, 2) + a * y.diff(t) + b * y - c * u,
           y.diff(t, 2) + a * t * y.diff(t) + b * y - c * u,
           y.diff(t, 2) + a * y.diff(t) + b * y**2 - c * u,
           y.diff(t, 2) + a * y.diff(t) + b * sp.sin(t) * y - c * u,
           y.diff(t, 2) + a * y * y.diff(t) + b * y - c * u,
           y.diff(t, 2) + a * y.diff(t) + b * y - c * u**2][idx]
    return t, y, u, lhs


def solve_symbolic(params):
    import sympy as sp

    t, y, u, lhs = _residual(*params)
    syms = sp.symbols("Y0 Y1 Y2 U0")
    expr = lhs.subs({y.diff(t, 2): syms[2], y.diff(t): syms[1]}).subs({y: syms[0], u: syms[3]})
    poly = sp.Poly(expr, *syms)
    if poly.total_degree() > 1:
        return "nonlinear"
    coeffs = [poly.coeff_monomial(v) for v in syms]
    return "linear time-varying" if any(c.has(t) for c in coeffs) else "linear time-invariant"


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    t, y, u, lhs = _residual(*params)
    import sympy as sp

    syms = sp.symbols("Y0 Y1 Y2 U0")
    expr = lhs.subs({y.diff(t, 2): syms[2], y.diff(t): syms[1]}).subs({y: syms[0], u: syms[3]})
    f = sp.lambdify((t, *syms), expr)
    rng = np.random.default_rng(0)
    p, q = rng.normal(size=4), rng.normal(size=4)
    # Independent route: test superposition (homogeneity and additivity) and time shift.
    t0 = 0.7
    additive = numbers_match(f(t0, *(p + q)), f(t0, *p) + f(t0, *q), rtol=1e-9, atol=1e-12)
    scaled = numbers_match(f(t0, *(3 * p)), 3 * f(t0, *p), rtol=1e-9, atol=1e-12)
    if not (additive and scaled):
        return "nonlinear"
    shift = numbers_match(f(t0, *p), f(t0 + 1.3, *p), rtol=1e-9, atol=1e-12)
    return "linear time-invariant" if shift else "linear time-varying"
