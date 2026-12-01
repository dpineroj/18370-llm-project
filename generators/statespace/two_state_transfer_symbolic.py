"""Symbolic transfer function of a two-state system with one symbolic entry.

Conventions: config/conventions.md.

xdot = Ax + Bu, y = Cx with a parameter a in A. G(s) = C (sI - A)^{-1} B is a rational function of
s and a; seeds vary the structure so the numerator and denominator both depend on a.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "State-space to transfer function",
    "family": "two-state-symbolic-transfer",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"$\\dot x=Ax+Bu$": "$\\dot x=Ax+Bu$"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    q, r = rng.choice([2, 3, 4, 5]), rng.choice([1, 2])
    c1, c2 = rng.choice([1, 2, 3]), rng.choice([1, -1, 2])
    prompt = (
        "A two-state system $\\dot x=Ax+Bu$, $y=Cx$ is given in components by "
        f"$\\dot x_{{1}}=x_{{2}}$, $\\dot x_{{2}}=-{q}x_{{1}}-a\\,x_{{2}}+{'' if r == 1 else r}u$ "
        f"and $y={'' if c1 == 1 else c1}x_{{1}}{'+' if c2 > 0 else '-'}"
        f"{'' if abs(c2) == 1 else abs(c2)}x_{{2}}$, where $a$ is a real parameter. "
        "Find the transfer function $Y(s)/U(s)$ as a single rational expression in $s$ and $a$."
    )
    return prompt, (q, r, c1, c2)


def solve_symbolic(params):
    import sympy as sp

    q, r, c1, c2 = params
    s, a = sp.symbols("s a")
    am = sp.Matrix([[0, 1], [-q, -a]])
    g = (sp.Matrix([[c1, c2]]) * (s * sp.eye(2) - am).inv() * sp.Matrix([0, r]))[0]
    return sp.factor(sp.cancel(g))


def solve_numeric(params):
    import sympy as sp

    from verify._lib.answer import numbers_match

    q, r, c1, c2 = params
    s, a = sp.symbols("s a")
    # Independent route: the companion form gives x1'' + a x1' + q x1 = r u directly, so
    # X1 = r U/(s^2 + a s + q) and Y = (c1 + c2 s) X1.
    out = sp.factor(sp.cancel((c1 + c2 * s) * r / (s**2 + a * s + q)))
    sample = {s: sp.Rational(2, 3) + sp.I, a: sp.Rational(5, 4)}
    assert numbers_match(abs(complex((out - solve_symbolic(params)).subs(sample))), 0.0,
                         rtol=0, atol=1e-12)
    return out
