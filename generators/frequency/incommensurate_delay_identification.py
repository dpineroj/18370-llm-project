"""Delay identifiability with incommensurate test tones. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Delay identifiability with incommensurate test tones",
    "family": "incommensurate-delay-identification",
    "axis_a": "A6",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {}


def render(seed):
    """The case data are fixed for this question."""
    return (
        r"""An ideal actuator is known to have $G(s)=e^{-\tau s}$ with finite $\tau\geq0$. Two noiseless tests return the full complex numbers $G(j)$ and $G(j\sqrt{2})$, with no unwrapped phase data and no upper bound on $\tau$. Do these two readings uniquely determine $\tau$? Answer yes or no and justify using the possible delay differences.""",
        None,
    )


def solve_symbolic(_params):
    return True


def solve_numeric(_params):
    import sympy as sp
    from verify._lib.answer import numbers_match

    # Equal readings require d=2*pi*m and sqrt(2)*m to be an integer.
    result = sp.sqrt(2).is_irrational is True
    expected = solve_symbolic(_params)
    actual_values = result if isinstance(result, tuple) else (result,)
    expected_values = expected if isinstance(expected, tuple) else (expected,)
    for actual, target in zip(actual_values, expected_values, strict=True):
        assert numbers_match(int(actual), int(target), rtol=1e-9, atol=1e-9)
    return result

