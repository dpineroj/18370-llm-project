"""Sensitivity magnitude at one frequency.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Disturbance attenuation by feedback",
    "family": "sensitivity-at-frequency",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "S = 1/(1+L)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A unity negative feedback loop has $L(s)=\dfrac{10}{s+1}$, time in seconds. An output "
        r"disturbance at $1$ rad/s is attenuated by the factor $|S(j1)|$, where $S=1/(1+L)$. "
        r"Give $|S(j1)|$ exactly.",
        (10, 1, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, w = params
    s = sp.I * w
    return sp.nsimplify(sp.Abs((s + a) / (s + a + k)))


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    k, a, w = params
    loop = k / (1j * w + a)
    value = abs(1 / (1 + loop))
    assert numbers_match(abs(1 + loop) * value, 1.0, atol=1e-12, rtol=0)
    return value
