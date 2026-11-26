"""Two-degree-of-freedom PI setpoint design. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Two-degree-of-freedom PI setpoint design",
    "family": "command-weight",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"initial rest": "Use zero-state command response."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "At initial rest a normalized plant is $P(s)=1/s$. The controller is "
        f"$U=({n}+1)(bR-Y)+{n}(R-Y)/s$, with scalar setpoint weight $b$. Design "
        f"the reference path so the mode at $s=-{n}$ is absent from the "
        "reference response and the DC gain stays one. Give the resulting "
        "reduced reference controller $U/R$ with $Y$ held at zero, as a rational "
        "function of $s$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    return (s + n) / s


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    s = sp.Symbol("s")
    A = np.array([[-n - 1.0, n], [-1, 0]])
    # Input direction must lie in the slow eigenspace of A.
    w, V = np.linalg.eig(A)
    vec = V[:, np.argmin(abs(w + 1))].real
    direct = vec[0] / vec[1]
    assert close(direct, round(direct))
    return round(direct) + n / s
