"""Stability under alternating shear maps. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Stability under alternating shear maps",
    "family": "alternating-shear-window",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""At even ticks a two-state sampled mechanism updates its state with a matrix whose rows are $(1,h)/2$ and $(0,1)/2$. At odd ticks the rows are $(1,0)/2$ and $(h,1)/2$, with the same real $h$. The products act on column states. Determine the open interval of $h$ for which every initial state approaches zero. Give its two endpoints as an ordered pair.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    return (-sp.Rational(3,2),sp.Rational(3,2))


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    h=sp.Symbol('h',real=True)
    M=sp.Matrix([[1,0],[h,1]])*sp.Matrix([[1,h],[0,1]])/4
    # M is positive definite; with product of eigenvalues 1/16 only its larger eigenvalue can hit one.
    result = tuple(sp.solve((sp.eye(2)-M).det(),h))
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

