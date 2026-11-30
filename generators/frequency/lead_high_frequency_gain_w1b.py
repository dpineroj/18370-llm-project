"""High-frequency gain of a lead compensator.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Compensator frequency response",
    "family": "lead-high-frequency-gain-w1b",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"high-frequency gain": "limit of |C(j omega)| as omega -> infinity"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A compensator is $C(s)=\dfrac{10(s+1)}{s+10}$. Give its high-frequency gain, "
        r"the limit of $|C(j\omega)|$ as $\omega\to\infty$, as an exact number.",
        (10, 1, 10),
    )


def solve_symbolic(params):
    import sympy as sp

    k, z, p = params
    s = sp.Symbol("s")
    return sp.limit(k * (s + z) / (s + p), s, sp.oo)


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    k, z, p = params
    vals = [abs(k * (1j * w + z) / (1j * w + p)) for w in (1e8, 1e9)]
    assert numbers_match(vals[0], vals[1], atol=1e-6, rtol=0)
    return round(vals[1], 6)
