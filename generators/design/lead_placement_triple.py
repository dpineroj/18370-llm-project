"""Lead compensator gain, pole and remaining closed-loop pole by exact pole placement.

Conventions: config/conventions.md. Pilot style M (multiple deliverables).
"""

META = {
    "target_section": "q3",
    "topic": "Lead compensator design by pole placement",
    "family": "lead-placement-triple",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "ordered triple": "answer format (a, b, c)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A plant $P(s)=\\dfrac{1}{s(s+2)}$ is controlled by $C(s)=\\dfrac{K(s+1)}{s+p}$ "
        "in unity negative feedback. Choose real $K$ and $p$ so that two of the three "
        "closed-loop poles are exactly $-2\\pm 2j$. Report the ordered triple "
        "$(K,p,s_3)$ where $s_3$ is the remaining closed-loop pole. Give exact values.",
        (2, 1, (2, 2)),
    )


def solve_symbolic(params):
    import sympy as sp

    a, z, (sigma, omega) = params
    s, k, p, r = sp.symbols("s k p r")
    char = sp.expand(s * (s + a) * (s + p) + k * (s + z))
    target = sp.expand(((s + sigma) ** 2 + omega**2) * (s + r))
    sol = sp.solve(sp.Poly(char - target, s).all_coeffs(), [k, p, r], dict=True)
    assert len(sol) == 1
    return sp.Tuple(sol[0][k], sol[0][p], -sol[0][r])


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, z, (sigma, omega) = params
    target = complex(-sigma, omega)

    # Independent route: for a trial pole p the gain is fixed by the magnitude
    # condition; the angle condition at the target pole then pins p.
    def angle_miss(p):
        val = (target + z) / (target * (target + a) * (target + p))
        return np.angle(-val)

    p = brentq(angle_miss, 1e-3, 50, xtol=1e-14)
    k = 1 / abs((target + z) / (target * (target + a) * (target + p)))
    poles = np.roots(np.polyadd(np.polymul([1, a, 0], [1, p]), [0, 0, k, k * z]))
    third = [x.real for x in poles if abs(x.imag) < 1e-6]
    assert len(third) == 1 and numbers_match(min(abs(poles - target)), 0.0, atol=1e-8, rtol=0)
    return (k, p, third[0])
