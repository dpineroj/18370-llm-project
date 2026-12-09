"""Matching the command and slope during PI transfer. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Matching the command and slope during PI transfer",
    "family": "slope-matched-pi-handoff",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""At a manual-to-automatic handoff the PI controller uses $u=2(r-q)+I$, $\dot I=3(r-q)$ and $\dot q=4(y-q)$. At the switching instant $r=2$, $\dot r=-1$ and $y=1$. The manual actuator command is $-1$ and its slope is zero. Both internal states can be initialized independently. Choose the ordered pair $(q(0),I(0))$ giving continuity of both command and first derivative. Give exact values.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    return (sp.Rational(4,5),-sp.Rational(17,5))


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    q,i = sp.symbols('q i')
    v=sp.solve([2*(2-q)+i+1, 2*(-1-4*(1-q))+3*(2-q)],(q,i))
    result = (v[q],v[i])
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

