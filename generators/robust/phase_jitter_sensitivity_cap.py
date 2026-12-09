"""Phase jitter permitted by a sensitivity cap. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Phase jitter permitted by a sensitivity cap",
    "family": "phase-jitter-sensitivity-cap",
    "axis_a": "A10",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""At one frequency the loop value is $L=2\exp(j(\pi/2+\theta))$ with unknown phase error $-\delta\leq\theta\leq\delta$ and $0\leq\delta\leq\pi/2$. The sensitivity is $S=1/(1+L)$. Find the largest half-width $\delta$ for which $|S|\leq1/2$ for every permitted error. Give an exact value in radians.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    return sp.asin(sp.Rational(1,4))


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    from scipy.optimize import brentq
    import cmath,math
    def excess(t):
        return abs(1/(1+2*cmath.exp(1j*(math.pi/2+t))))-0.5
    result = brentq(excess,0,math.pi/2)
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

