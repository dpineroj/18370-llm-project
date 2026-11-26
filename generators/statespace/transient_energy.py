"""Transient energy growth in a stable system. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Transient energy growth in a stable system",
    "family": "transient-energy",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D2",
    "choices": ["A", "B", "C"],
}
CONVENTIONS = {
    "zero input": "Autonomous dynamics.",
    "Euclidean energy": "Sum of squared coordinates.",
    "initial states": "The claim is uniform over all initial states.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 3 * n > 2 * n
    return (
        f"With zero input the normalized system obeys $\\dot x_1=-{n}x_1+{3 * n}x_2$, "
        f"$\\dot x_2=-{n}x_2$. A claim says Euclidean energy $E=x_1^2+x_2^2$ can "
        "never increase for any initial states because the eigenvalues are negative. "
        "Which reasoning is valid? A: the negative eigenvalues prove monotone decay. "
        "B: energy initially grows at $(1,1)$ even though every trajectory decays. "
        "C: this matrix has a positive eigenvalue because energy initially grows. "
        "Give only A, B, or C.",
        n,
    )


def solve_symbolic(n):
    # x2=e^-nt x20; x1=e^-nt(x10+3nt*x20). At (1,1), E'=2n.
    assert 2 * (-n + 3 * n) + 2 * (-n) > 0
    return "B"


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    a = np.array([[-n, 3 * n], [0, -n]])
    x = np.ones(2)
    assert numbers_match(max(np.linalg.eigvals(a).real), -n, atol=1e-10, rtol=0)
    return "B" if np.linalg.norm(expm(0.001 * a) @ x) > np.linalg.norm(x) else "A"
