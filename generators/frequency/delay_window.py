"""First delay-induced loss of stability. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "First delay-induced loss of stability",
    "family": "delay-window",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "Negative sign at the summing junction.",
    "first loss": "Delay range connected to zero.",
    "rad/s": "Continuous angular frequencies.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 * n > n > 0
    return (
        f"A continuous-time unity negative feedback loop has "
        f"$L(s)={2 * n}e^{{-sT}}/(s+{n})$, where $T\\geq0$ is a pure delay in seconds. "
        "With frequencies in rad/s, determine the delay interval from zero to the first loss "
        "of strict characteristic-root stability. It has the form $0\\leq T<U$. Give "
        "the exact endpoint $U$ in seconds; radicals and pi are allowed.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # |L|=1 fixes w=sqrt(3)n; the delay must supply the remaining 2pi/3 of lag.
    return 2 * sp.pi / (3 * sp.sqrt(3) * n)


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import root

    from verify._lib.answer import numbers_match

    def residual(pair):
        w, t = pair
        v = 1j * w + n + 2 * n * np.exp(-1j * w * t)
        return [v.real, v.imag]

    sol = root(residual, [1.7 * n, 1.2 / n], tol=1e-12)
    assert sol.success
    w, t = sol.x
    assert 0 < w * t < np.pi and numbers_match(
        np.linalg.norm(residual(sol.x)), 0, rtol=0, atol=1e-10
    )
    return t
