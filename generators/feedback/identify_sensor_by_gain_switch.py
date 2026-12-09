"""Identifying a sensor by switching an actuator gain. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Identifying a sensor by switching an actuator gain",
    "family": "identify-sensor-by-gain-switch",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""Two stable experiments use the same unknown positive plant DC gain $p$ and sensor DC gain $h$. The measured physical output is $y$, and at equilibrium the actuator drives the plant with $g(r-hy)$. The measured ratios $y/r$ are $m$ at $g=1$ and $n$ at $g=2$. Both measurements are exact and compatible with finite positive gains. Eliminate $p$ and give $h$ as a function of $m,n$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    m, n = sp.symbols("m n", positive=True)
    return 2/n-1/m


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    m, n = sp.symbols("m n", positive=True)
    p,h = sp.symbols('p h')
    result = sp.solve([m-p*(1-h*m), n-2*p*(1-h*n)], (p,h), dict=True)[0][h]
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

