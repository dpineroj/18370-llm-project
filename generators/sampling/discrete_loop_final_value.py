"""Final value of a discrete unity-feedback step response.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Discrete final value theorem",
    "family": "discrete-loop-final-value",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "e[k] = r[k] - y[k]", "unit step": "r[k] = 1 for k >= 0"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A discrete-time plant $G(z)=\dfrac{1}{z-0.9}$ is controlled by the gain $K=0.25$ in "
        r"unity negative feedback. For a unit step reference, give the exact final value of the "
        r"output.",
        (0.25, 0.9),
    )


def solve_symbolic(params):
    import sympy as sp

    k, p = (sp.nsimplify(x) for x in params)
    z = sp.Symbol("z")
    t = k / (z - p) / (1 + k / (z - p))
    assert abs(p - k) < 1  # closed-loop pole inside the unit circle
    return sp.simplify(t.subs(z, 1))


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    k, p = params
    y = 0.0
    for _ in range(400):
        y = p * y + k * (1.0 - y)
    y2 = p * y + k * (1.0 - y)
    assert numbers_match(y, y2, atol=1e-12, rtol=0)
    return y
