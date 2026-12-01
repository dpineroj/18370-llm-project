"""Stability of x = 0 for scalar systems whose linearization is inconclusive.

Conventions: config/conventions.md.

xdot = -c x^3 (asymptotically stable), xdot = c x^3 (unstable), xdot = -c x^3 + d x^2
(unstable: x^2 dominates near 0 and pushes x > 0 away). In all three the linearization at 0 is
xdot = 0. V = x^2 decides the first two; the sign of f on each side of 0 decides all three.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Stability when linearization fails",
    "family": "cubic-scalar-stability-decision",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"asymptotically stable": "asymptotically stable"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind = ("neg_cubic", "pos_cubic", "quad_cubic")[seed % 3]
    c, d = rng.choice([1, 2, 3, 5]), rng.choice([1, 2, 4])
    cc = "" if c == 1 else str(c)
    rhs = {"neg_cubic": f"-{cc}x^{{3}}", "pos_cubic": f"{cc}x^{{3}}",
           "quad_cubic": f"-{cc}x^{{3}}+{'' if d == 1 else d}x^{{2}}"}[kind]
    prompt = (
        f"Is the equilibrium $x=0$ of the scalar system $\\dot x={rhs}$ asymptotically stable? "
        "Answer true or false."
    )
    return prompt, (kind, c, d)


def _f(kind, c, d):
    import sympy as sp

    x = sp.Symbol("x", real=True)
    return x, {"neg_cubic": -c * x**3, "pos_cubic": c * x**3,
               "quad_cubic": -c * x**3 + d * x**2}[kind]


def solve_symbolic(params):
    import sympy as sp

    x, f = _f(*params)
    eps = sp.Symbol("e", positive=True)
    # Asymptotically stable iff f < 0 just right of 0 and f > 0 just left of 0.
    right = sp.limit(f.subs(x, eps) / eps**2, eps, 0, "+")
    left = sp.limit(f.subs(x, -eps) / eps**2, eps, 0, "+")
    if right == 0 and left == 0:
        right = sp.limit(f.subs(x, eps) / eps**3, eps, 0, "+")
        left = sp.limit(f.subs(x, -eps) / eps**3, eps, 0, "+")
    return bool(right < 0 and left > 0)


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    kind, c, d = params
    f = {"neg_cubic": lambda x: -c * x**3, "pos_cubic": lambda x: c * x**3,
         "quad_cubic": lambda x: -c * x**3 + d * x**2}[kind]
    # Independent route: simulate from small initial conditions on both sides.
    def escape(t, x):
        return abs(x[0]) - 0.5

    escape.terminal = True
    ends = []
    for x0 in (0.05, -0.05):
        sol = solve_ivp(lambda t, x: [f(x[0])], (0, 2000), [x0], rtol=1e-9, atol=1e-12,
                        events=escape)
        ends.append(abs(sol.y[0, -1]))
    converges = all(e < 0.02 for e in ends)
    assert numbers_match(float(converges), float(all(e < 0.05 for e in ends)), rtol=0, atol=0)
    return converges
