"""PI design from tracking and pole placement. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "PI design from tracking and pole placement",
    "family": "pi-ramp-pole",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "Error is reference minus output.",
    "zero initial conditions": "Zero-state tracking experiment.",
    "unit-slope ramp": "Slope one in normalized time.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 1
    return (
        f"In normalized units a unity negative feedback loop uses $P(s)=1/(s+{n})$ and "
        "$C(s)=k_p+k_i/s$, with zero initial conditions. For a unit-slope ramp require "
        f"steady tracking error $1/{n}$. Also require a closed-loop characteristic pole "
        f"at $s=-{2 * n}$. Select positive PI gains satisfying both requirements. "
        "Give only the exact proportional gain $k_p$.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    # Ramp offset fixes ki=n**2. Substitute the target pole in the characteristic equation.
    return Fraction(n * n + (2 * n) ** 2, 2 * n) - n


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import root

    from verify._lib.answer import numbers_match

    def conditions(gains):
        kp, ki = gains
        # Ramp tracking equilibrium in derivative coordinates: y'=1, u'=n, integrator rate=e.
        mat = np.array([[-n - kp, ki], [-1.0, 0.0]])
        return [ki / n - n, np.linalg.det((-2 * n) * np.eye(2) - mat)]

    sol = root(conditions, [n, n * n / 2])
    assert sol.success
    kp, ki = sol.x
    assert max(np.roots([1, n + kp, ki]).real) < 0 and numbers_match(
        ki, n * n, rtol=1e-9, atol=1e-10
    )
    return kp
