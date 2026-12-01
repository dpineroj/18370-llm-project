"""Stability type of the nonzero equilibrium of a scalar system with quadratic drift.

Conventions: config/conventions.md.

xdot = -a x + b x^2 + u0 with constant input. Equilibria solve b x^2 - a x + u0 = 0; the one
asked about is classified by the sign of f'(x*) = -a + 2 b x* (negative: asymptotically stable,
positive: unstable). Seeds pick the smaller or the larger equilibrium so both answers occur.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Equilibrium stability of a nonlinear system",
    "family": "quadratic-drift-equilibrium-stability",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D3",
    "choices": ("asymptotically stable", "unstable"),
}
CONVENTIONS = {"asymptotically stable": "asymptotically stable"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    which = "larger" if seed % 2 else "smaller"
    while True:
        a, b, u0 = rng.randint(2, 7), rng.randint(1, 3), rng.randint(1, 4)
        if a * a - 4 * b * u0 > 0:
            break
    prompt = (
        "A scalar system with constant input obeys "
        f"$\\dot x=-{a}x+{'' if b == 1 else b}x^{{2}}+{u0}$. It has two real equilibria. Consider "
        f"the {which} of the two. Is it asymptotically stable or unstable? Answer with exactly "
        "one of: asymptotically stable, unstable."
    )
    return prompt, (a, b, u0, which)


def solve_symbolic(params):
    import sympy as sp

    a, b, u0, which = params
    x = sp.Symbol("x", real=True)
    f = -a * x + b * x**2 + u0
    roots = sorted(sp.solve(f, x), key=lambda r: float(r))
    xs = roots[1] if which == "larger" else roots[0]
    slope = sp.simplify(sp.diff(f, x).subs(x, xs))
    return "asymptotically stable" if slope < 0 else "unstable"


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a, b, u0, which = params
    roots = np.sort(np.roots([b, -a, u0]).real)
    xs = roots[1] if which == "larger" else roots[0]
    # Independent route: simulate from small perturbations on both sides of the equilibrium.
    gap = float(roots[1] - roots[0])
    ends = []
    for side in (-1, 1):
        sol = solve_ivp(lambda t, x: -a * x + b * x**2 + u0, (0, 20), [xs + side * 0.05 * gap],
                        rtol=1e-10, atol=1e-12, events=lambda t, x: abs(x[0]) - 1e6)
        ends.append(sol.y[0, -1])
    returns = all(numbers_match(float(e), float(xs), rtol=0, atol=1e-6) for e in ends)
    return "asymptotically stable" if returns else "unstable"

