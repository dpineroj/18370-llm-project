"""Noise covariance after an overlapping sensor average. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Noise covariance after an overlapping sensor average",
    "family": "covariance-after-averaging",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""A digital sensor samples real zero-mean noise $w_k$ with $\mathbb{E}[w_iw_j]=0$ for $i\ne j$ and $\mathbb{E}[w_k^2]=v>0$ for all integer indices. It reports $m_k=(w_k+w_{k-1})/2$. The controller differentiates those reports using $d_k=(m_k-m_{k-1})/T$ with $T>0$. Derive $\mathbb{E}[d_k d_{k-2}]$ as a function of $v,T$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    v, T = sp.symbols("v T", positive=True)
    return -v/(4*T**2)


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    v, T = sp.symbols("v T", positive=True)
    # Coefficients against [w_k,...,w_(k-4)] after subtracting adjacent averages.
    a=sp.Matrix([1,0,-1,0,0])/(2*T)
    b=sp.Matrix([0,0,1,0,-1])/(2*T)
    result = a.dot(b)*v
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

