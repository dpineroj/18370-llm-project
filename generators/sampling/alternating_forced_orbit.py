"""Periodic initialization of an alternating hold. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Periodic initialization of an alternating hold",
    "family": "alternating-forced-orbit",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""A sampled drive alternates two update laws indefinitely. At even ticks it uses $x_{k+1}=x_k/2+r$; at odd ticks it uses $x_{k+1}=-x_k/4+2r$, for fixed real command $r$. Find the unique initial state at tick zero that puts the drive immediately on its period-two steady response. Give $x_0$ as a function of $r$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    r = sp.symbols("r", positive=True)
    return 14*r/9


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    r = sp.symbols("r", positive=True)
    x = sp.Symbol('x')
    result = sp.solve(sp.Eq(x, -(x/2+r)/4+2*r), x)[0]
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

