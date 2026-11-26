"""Frequency-domain dissipativity of an impedance. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Frequency-domain dissipativity of an impedance",
    "family": "dissipative-gains",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"nonnegative": "Zero dissipation is admissible."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized linear mechanical impedance has force-to-velocity ratio "
        f"$Z(s)=1+k/(s+{n})$. For sinusoidal velocity of unit peak amplitude the "
        f"mean absorbed power is $\\mathrm{{Re}}(Z(j\\omega))/2$. Which integer gains in "
        f"$-{n + 2}\\leq k\\leq0$ give nonnegative mean power at every $\\omega\\geq0$, "
        f"including zero under the stated formula? Give the integer set in increasing "
        f"order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(*range(-n, 1))


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    # A negative real-axis intercept is detected by a violating sinusoidal test.
    omega = np.linspace(0, 10 * n, 401)
    allowed = []
    for k in range(-n - 2, 1):
        power = (1 + k / (1j * omega + n)).real / 2
        if min(power) > 0 or numbers_match(min(power), 0, atol=1e-12, rtol=0):
            allowed.append(k)
    return sp.FiniteSet(*allowed)
