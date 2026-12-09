"""Recovering a decay factor despite instrument drift. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Recovering a decay factor despite instrument drift",
    "family": "drift-invariant-decay",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""A free scalar mode satisfies $x_{k+1}=\rho x_k$ with $0<\rho<1$ and $x_0\ne0$. Its sensor reports $y_k=x_k+a+bk$ with unknown affine drift. Four exact samples are $p=y_0$, $q=y_1$, $r=y_2$, and $t=y_3$. Derive $\rho$ in terms of these four readings only.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    p, q, r, t = sp.symbols("p q r t", positive=True)
    return (t-2*r+q)/(r-2*q+p)


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    p, q, r, t = sp.symbols("p q r t", positive=True)
    z=sp.Symbol('z')
    # Annihilate the geometric mode, then require the remaining affine trend's second difference to vanish.
    result = sp.solve((t-z*r)-2*(r-z*q)+(q-z*p),z)[0]
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: (i + 2)**2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

