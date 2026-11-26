"""Interstage disturbance transfer after cancellation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Interstage disturbance transfer after cancellation",
    "family": "interstage-disturbance",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
    "choices": ["A", "B", "C"],
}
CONVENTIONS = {
    "initial rest": "Both blocks have zero initial states.",
    "interstage disturbance": "Disturbance enters between the two specified blocks.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    gain = 2 * n
    assert gain - n == n and n > 0
    return (
        f"In normalized continuous time, two blocks at initial rest obey $v=G_1 u$, "
        f"$y=G_2(v+d)$, $u=-{gain}y$, where $G_1=(s+{n})/(s-{n})$ and $G_2=1/(s+{n})$ "
        "in Laplace notation. Derive the reduced transfer from the interstage disturbance "
        f"$d$ to $y$. A: $1/(s+{n})$. B: $(s-{n})/(s+{n})^2$. C: "
        f"$(s+{n})/(s-{n})^2$. Give the letter of the exact expression.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    g1 = (s + n) / (s - n)
    g2 = 1 / (s + n)
    h = sp.cancel(g2 / (1 + 2 * n * g1 * g2))
    options = {"A": 1 / (s + n), "B": (s - n) / (s + n) ** 2, "C": (s + n) / (s - n) ** 2}
    return next(k for k, v in options.items() if sp.cancel(h - v) == 0)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    # Solve directly for the three signal amplitudes at s=0 with d=1.
    u, v, y = np.linalg.solve([[1, 0, 2 * n], [1, 1, 0], [0, -1, n]], [0, 0, 1])
    assert numbers_match(u, -2 * n * y, atol=1e-12, rtol=0)
    # A and C have identical DC gain. The negative result singles out B.
    assert y < 0
    return "B" if numbers_match(y, -1 / n, rtol=0, atol=1e-12) else "A"
