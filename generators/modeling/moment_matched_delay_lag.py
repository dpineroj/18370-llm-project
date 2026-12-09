"""A delay and lag matched by impulse moments. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "A delay and lag matched by impulse moments",
    "family": "moment-matched-delay-lag",
    "axis_a": "A1",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""Approximate $G(s)=1/(1+s/2)^2$ by $H(s)=e^{-ds}/(1+\tau s)$ with $d\geq0,\ \tau>0$. Both have unit DC gain. Choose $d,\tau$ so that the first and second derivatives at $s=0$ also match those of $G$. Give the unique ordered pair $(d,\tau)$ in exact form.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    return (1-sp.sqrt(2)/2,sp.sqrt(2)/2)


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    s,d,t=sp.symbols('s d t',real=True)
    H=sp.exp(-d*s)/(1+t*s)
    G=(1+s/2)**-2
    sols=sp.solve([sp.diff(H-G,s,k).subs(s,0) for k in (1,2)],(d,t))
    result = next((a,b) for a,b in sols if b>0)
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

