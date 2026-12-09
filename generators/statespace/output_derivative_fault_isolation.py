"""Separating a constant input fault from state offsets. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Separating a constant input fault from state offsets",
    "family": "output-derivative-fault-isolation",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""A linear actuator obeys $\dot x_1=-2x_1+f$, $\dot x_2=-3x_2+f$ and $y=x_1+x_2$. The fault $f$ is an unknown real constant and the initial state is unknown. At one instant the exact output, slope and curvature are $p=y$, $q=\dot y$, and $r=\ddot y$. Eliminate the state and express $f$ solely in terms of $p,q,r$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    p, q, r = sp.symbols("p q r", positive=True)
    return (6*p+5*q+r)/5


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    p, q, r = sp.symbols("p q r", positive=True)
    x,z,f=sp.symbols('x z f')
    sol=sp.solve([x+z-p,-2*x-3*z+2*f-q,4*x+9*z-5*f-r],(x,z,f))
    result = sol[f]
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

