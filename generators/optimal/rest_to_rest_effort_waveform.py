"""Minimum-energy rest-to-rest acceleration waveform. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Minimum-energy rest-to-rest acceleration waveform",
    "family": "rest-to-rest-effort-waveform",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""For a unit mass $\ddot x=u$ on $0\leq t\leq T$, choose a real square-integrable acceleration minimizing $\int_0^T u(t)^2\,dt$. The initial position and velocity are zero; the final position is $d>0$ and the final velocity is zero. Give the unique minimizing waveform $u(t)$ up to equality almost everywhere, in terms of $d,T,t$.""",
        None,
    )


def solve_symbolic(_params):
    import sympy as sp

    d, T, t = sp.symbols("d T t", positive=True)
    return 6*d*(T-2*t)/T**3


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    d, T, t = sp.symbols("d T t", positive=True)
    a,b,z=sp.symbols('a b z')
    # Endpoint functionals have kernels 1 and T-z; orthogonal inputs only add energy.
    u=a+b*z
    sol=sp.solve([sp.integrate(u,(z,0,T)),sp.integrate((T-z)*u,(z,0,T))-d],(a,b))
    result = (a+b*t).subs(sol)
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        actual, target = sp.sympify(actual), sp.sympify(target)
        sample = {v: i + 2 for i, v in enumerate(sorted(actual.free_symbols | target.free_symbols, key=str))}
        assert numbers_match(float(actual.subs(sample)), float(target.subs(sample)), rtol=1e-9, atol=1e-9)
    return result

