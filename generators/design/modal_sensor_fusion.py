"""Sensor weights for isolating a physical mode. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Sensor weights for isolating a physical mode",
    "family": "modal-sensor-fusion",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""Three free modes have mutually distinct decay rates. Sensors report $y_1=x_1+2x_2$, $y_2=x_2+3x_3$ and $y_3=2x_1+x_3$. Design a static readout $w_1y_1+w_2y_2+w_3y_3$ that reproduces $x_2$ for every initial state and every time. Give the unique ordered triple of weights.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    return (sp.Rational(6,13),sp.Rational(1,13),-sp.Rational(3,13))


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    M=sp.Matrix([[1,2,0],[0,1,3],[2,0,1]])
    result = tuple(M.T.inv()*sp.Matrix([0,1,0]))
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

