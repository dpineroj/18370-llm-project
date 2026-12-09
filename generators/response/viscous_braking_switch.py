"""Stopping surface with viscous drag. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Stopping surface with viscous drag",
    "family": "viscous-braking-switch",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""A cart moving toward a target has $\dot x=v$ and, under full braking while $v>0$, $\dot v=-a-bv$ with $a,b>0$. The brake is released at the first instant of zero speed. At speed $v_0>0$, how much distance must remain to the target to stop exactly there under full braking? Give the exact distance in terms of $a,b,v_0$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    a, b, v_0 = sp.symbols("a b v_0", positive=True)
    return v_0/b-a*sp.log(1+b*v_0/a)/b**2


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    a, b, v_0 = sp.symbols("a b v_0", positive=True)
    v=sp.Symbol('v',positive=True)
    result = sp.expand_log(sp.integrate(v/(a+b*v),(v,0,v_0)),force=True)
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

