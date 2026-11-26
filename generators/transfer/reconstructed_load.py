"""Disturbance reconstruction from logged signals. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Disturbance reconstruction from actuator and sensor records",
    "family": "reconstructed-load",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"physical input": "The unknown load adds after the recorded actuator effort."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "At initial rest a normalized feedback experiment obeys "
        f"$Y=(U+D)/(s+{n})$ and $U=-2(Y+N)$. Here $D$ adds at the physical input "
        "and $N$ is an arbitrary unknown sensor disturbance. The logger provides "
        "$U$ and $M=Y+U/(s+1)$, not the controller's sensor reading. To recover "
        "$D$ exactly as $D=A(s)M+B(s)U$, give only the reduced rational "
        "coefficient $B(s)$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    return sp.cancel(-(s + n) / (s + 1) - 1)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    s = sp.Symbol("s")
    points = np.array(
        [1.0, 3.0]
    )  # Excite U independently with sensor noise and hold logged M at zero.
    ys = -1 / (points + 1)
    ds = (points + n) * ys - 1
    coef = np.polyfit(points, ds * (points + 1), 1)
    assert all(close(v, round(v)) for v in coef)
    return (round(coef[0]) * s + round(coef[1])) / (s + 1)
