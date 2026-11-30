"""Transfer function of an inverting op-amp integrator.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Electronic modeling",
    "family": "opamp-inverting-integrator-w1a",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"ideal op-amp": "virtual ground at the inverting input, no input current"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An ideal op-amp has its non-inverting input grounded. The input voltage $v_i$ "
        r"drives the inverting input through a $10$ k$\Omega$ resistor, and a $1\ \mu$F "
        r"capacitor connects the output to the inverting input. Give the transfer function "
        r"$V_o(s)/V_i(s)$ exactly, with time in seconds.",
        (10000, 1e-6),
    )


def solve_symbolic(params):
    import sympy as sp

    r, c = (sp.nsimplify(x) for x in params)
    s = sp.Symbol("s")
    return sp.simplify(-(1 / (c * s)) / r)


def solve_numeric(params):
    import sympy as sp

    from verify._lib.answer import numbers_match

    r, c = params
    # Virtual ground: vi/R + C dvo/dt = 0, so dvo/dt = -vi/(R C).
    gain = -1 / (r * c)
    assert numbers_match(gain, round(gain), atol=1e-9, rtol=0)
    return sp.Integer(round(gain)) / sp.Symbol("s")
