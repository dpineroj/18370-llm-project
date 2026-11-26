"""Additive model uncertainty in the Nyquist plane. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Additive model uncertainty in the Nyquist plane",
    "family": "uncertainty-disk",
    "axis_a": "A10",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"closed disk": "All boundary perturbations included."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"At one specified frequency the nominal open-loop Nyquist point is "
        f"$-1+{3 * n}j$. Additive uncertainty permits every complex perturbation in "
        f"the closed disk of radius $r\\geq0$ centered at zero. Justify whether every "
        f"allowed perturbed point stays at least {n} units from the critical point "
        f"$-1$ by finding the limiting perturbation direction. End with the largest "
        f"admissible $r$ as one integer.",
        n,
    )


def solve_symbolic(n):
    return 3 * n - n


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    # Solve for contact along the radial direction, checking distances around the boundary.
    angles = np.arange(360) * np.pi / 180

    def gap(radius):
        return np.min(abs(3 * n * 1j + radius * np.exp(1j * angles))) - n

    root = brentq(gap, 0, 3 * n)
    assert numbers_match(root, round(root), atol=1e-9, rtol=0)
    return round(root)
