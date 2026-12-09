"""Time to leave saturation with integrator back-calculation. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Time to leave saturation with integrator back-calculation",
    "family": "saturation-windup-release",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""A PI actuator has raw command $v=P+I$, applied command $u=\min(v,U)$, and integrator law $\dot I=-a+b(u-v)$ with constants $a,b>0$. The proportional term $P$ and upper limit $U$ are constant throughout the experiment. Initially $v(0)=U+e$ with $e>0$. Derive the first time at which the raw command reaches $U$, in terms of $a,b,e$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    a, b, e = sp.symbols("a b e", positive=True)
    return sp.log(1+b*e/a)/b


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    a, b, e = sp.symbols("a b e", positive=True)
    z=sp.Symbol('z',positive=True)
    result = sp.integrate(1/(a+b*z),(z,0,e))
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

