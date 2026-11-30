"""Guaranteed gain margin from the peak sensitivity. Conventions: config/conventions.md."""

META = {
    "target_section": "q2",
    "topic": "Robustness margins from peak sensitivity",
    "family": "ms-gain-margin-bound",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "peak sensitivity": "M_s = max |1/(1+L(jw))|",
    "plain ratio": "gain margin not in decibels",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A stable unity negative feedback loop has peak sensitivity "
        r"$M_s=\max_\omega |1/(1+L(j\omega))|=2$. The standard bound says the gain "
        r"margin is at least $M_s/(M_s-1)$. Give this guaranteed lower bound on the "
        r"gain margin as a plain ratio (not in decibels).",
        2,
    )


def solve_symbolic(ms):
    import sympy as sp

    return sp.Rational(ms) / (ms - 1)


def solve_numeric(ms):
    from verify._lib.answer import numbers_match

    # Independent route: the Nyquist curve stays outside the disk |1+L| < 1/ms, so a
    # real-axis crossing at -1/gm needs 1 - 1/gm >= 1/ms; solve for gm.
    gm = 1 / (1 - 1 / ms)
    assert numbers_match(1 - 1 /