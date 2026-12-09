"""Force authority with coupled motor current limits. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Force authority with coupled motor current limits",
    "family": "elliptical-drive-authority",
    "axis_a": "A8",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""Two signed motor commands produce total force $f=u+v$. A shared power converter permits precisely the commands satisfying $(u-v)^2+(u+2v)^2\leq b^2$, with $b>0$. The reachable forces form the closed interval $[-F,F]$. Derive its positive endpoint $F$ in terms of $b$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    b = sp.symbols("b", positive=True)
    return sp.sqrt(5)*b/3


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    b = sp.symbols("b", positive=True)
    M = sp.Matrix([[1,-1],[1,2]])
    c = sp.Matrix([1,1])
    result = b*sp.sqrt((c.T*(M.T*M).inv()*c)[0])
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

