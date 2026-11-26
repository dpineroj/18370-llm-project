"""Mean lag of a cascade. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Mean lag of a cascade",
    "family": "cascade-delay-moment",
    "axis_a": "A2",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {
    "unit area": "Each impulse response integrates to one.",
    "first moment": "Time-weighted impulse-response integral.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"Two stable causal filters with nonnegative unit area impulse responses are "
        f"cascaded at initial rest. Their first moments are {n} s and {n + 2} s "
        f"respectively. Justify the cascade mean lag using the convolution integral: "
        f"what is the exact first moment of the combined impulse response in seconds? "
        f"Give one line of convolution reasoning and end with the exact value.",
        n,
    )


def solve_symbolic(n):
    # Substitute t=u+v in the convolution moment; the other factor integrates to unity.
    return n + (n + 2)


def solve_numeric(n):
    from verify._lib.answer import numbers_match

    # Independent transform check: evaluate representative normalized exponential kernels.
    # The derivative of the product at zero depends only on the two DC values and slopes.
    s = 1e-16j
    product = 1 / ((1 + n * s) * (1 + (n + 2) * s))
    lag = -product.imag / s.imag
    assert numbers_match(abs(product), 1, rtol=0, atol=1e-12)
    return lag
