"""DC gain preserved by zero-order-hold discretization.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Zero-order hold discretization",
    "family": "zoh-dc-gain",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"zero-order hold": "piecewise-constant input over each sample period"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"The plant $G(s)=\dfrac{3}{s+2}$ is discretized with a zero-order hold and sampling "
        r"period $T=0.1$ s to obtain $G_d(z)$. Give the exact DC gain $G_d(1)$.",
        (3, 2, 0.1),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, t = params
    z = sp.Symbol("z")
    e = sp.exp(-a * sp.nsimplify(t))
    gd = sp.Rational(k, a) * (1 - e) / (z - e)
    return sp.simplify(gd.subs(z, 1))


def solve_numeric(params):
    import numpy as np
    from scipy.signal import cont2discrete

    from verify._lib.answer import numbers_match

    k, a, t = params
    num, den, _ = cont2discrete(([k], [1, a]), t, method="zoh")
    gain = np.polyval(num[0], 1) / np.polyval(den, 1)
    assert numbers_match(gain, k / a, atol=1e-9, rtol=0)
    return round(float(gain), 10)
