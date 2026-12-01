"""True/false: does V = x1^2 + x2^2 have a negative definite derivative along the flow?

Conventions: config/conventions.md.

x1' = -a x1 + b x2, x2' = -c x1 - d x2^3. Then Vdot = -2a x1^2 + 2(b - c) x1 x2 - 2d x2^4. For
b = c the cross term vanishes and Vdot is negative definite; for b != c the x1 x2 term dominates
x2^4 near the origin along x1 = eps x2 with suitable sign, so Vdot takes positive values
arbitrarily close to the origin and is not negative definite. Seeds give both outcomes.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Lyapunov function check",
    "family": "quadratic-lyapunov-derivative-claim",
    "axis_a": "A10",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"negative definite": "negative definite"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, d = rng.randint(1, 4), rng.randint(1, 3)
    b = rng.randint(1, 5)
    c = b if seed % 2 == 0 else rng.choice([x for x in range(1, 6) if x != b])
    prompt = (
        f"For the system $\\dot x_{{1}}=-{a if a > 1 else ''}x_{{1}}+{b if b > 1 else ''}x_{{2}}$, "
        f"$\\dot x_{{2}}=-{c if c > 1 else ''}x_{{1}}-{d if d > 1 else ''}x_{{2}}^{{3}}$, consider "
        "$V(x)=x_{1}^{2}+x_{2}^{2}$. Claim: the time derivative $\\dot V$ along trajectories is "
        "negative definite on a neighborhood of the origin (negative at every nonzero point of "
        "that neighborhood). Is the claim true or false? Answer true or false."
    )
    return prompt, (a, b, c, d)


def solve_symbolic(params):
    import sympy as sp

    a, b, c, d = params
    x1, x2 = sp.symbols("x1 x2", real=True)
    vdot = sp.expand(2 * x1 * (-a * x1 + b * x2) + 2 * x2 * (-c * x1 - d * x2**3))
    cross = vdot.coeff(x1, 1).coeff(x2, 1)
    # With no cross term Vdot = -2a x1^2 - 2d x2^4 < 0 away from 0; otherwise indefinite.
    return bool(cross == 0)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, b, c, d = params
    # Independent route: search for positive values of Vdot on shrinking circles.
    positive_found = False
    for r in (1e-1, 1e-2, 1e-3):
        th = np.linspace(0, 2 * np.pi, 20001)
        x1, x2 = r * np.cos(th), r * np.sin(th)
        vdot = 2 * x1 * (-a * x1 + b * x2) + 2 * x2 * (-c * x1 - d * x2**3)
        x1b, x2b = r**2 * np.cos(th), r * np.sin(th)
        vdot_b = 2 * x1b * (-a * x1b + b * x2b) + 2 * x2b * (-c * x1b - d * x2b**3)
        if np.max(vdot) > 0 or np.max(vdot_b) > 0:
            positive_found = True
    assert numbers_match(float(b == c), float(not positive_found), rtol=0, atol=0)
    return not positive_found
