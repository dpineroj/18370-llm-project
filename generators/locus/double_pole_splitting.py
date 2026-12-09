"""Local splitting rate at a repeated open-loop pole. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Local splitting rate at a repeated open-loop pole",
    "family": "double-pole-splitting",
    "axis_a": "A5",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""A unity negative feedback loop has $L(s)=K(s+b)/(s+a)^2$, with $b>a>0$. At small $K>0$, let $s_+(K)$ be the closed-loop pole with positive imaginary part. Derive the limit of $(\operatorname{Im}s_+(K))^2/K$ as $K$ decreases to zero. Express it in terms of $a,b$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    a, b = sp.symbols("a b", positive=True)
    return b-a


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    a, b = sp.symbols("a b", positive=True)
    s,k=sp.symbols('s k',real=True)
    discriminant=sp.discriminant((s+a)**2+k*(s+b),s)
    result = sp.limit(-discriminant/(4*k),k,0)
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

