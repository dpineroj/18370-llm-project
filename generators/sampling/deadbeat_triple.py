"""Deadbeat state feedback gains and settling step count for a sampled plant.

Conventions: config/conventions.md. Pilot style M (multiple deliverables).
"""

META = {
    "target_section": "q3",
    "topic": "Deadbeat state feedback",
    "family": "deadbeat-gain-triple",
    "axis_a": "A9",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "deadbeat": "all closed-loop eigenvalues at z = 0",
    "ordered triple": "answer format (a, b, c)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A sampled plant has state update $x[k+1]=Ax[k]+Bu[k]$ with "
        "$A$ having rows $(1,2)$ and $(0,1/2)$ and $B=(0,1)^T$. "
        "Design state feedback "
        "$u[k]=-k_1x_1[k]-k_2x_2[k]$ that is deadbeat (both closed-loop eigenvalues "
        "at $z=0$). Report the ordered triple $(k_1,k_2,N)$, where $N$ is the "
        "smallest number of steps after which $x[N]=0$ for every initial state. "
        "Give exact values as an ordered triple.",
        ((1, 2), (0, 2)),  # A entries as (a11, a12), (a21, 1/a22)
    )


def solve_symbolic(params):
    import sympy as sp

    (a11, a12), (a21, inv22) = params
    z, k1, k2 = sp.symbols("z k1 k2")
    a = sp.Matrix([[a11, a12], [a21, sp.Rational(1, inv22)]])
    b = sp.Matrix([0, 1])
    closed = a - b * sp.Matrix([[k1, k2]])
    coeffs = sp.Poly((z * sp.eye(2) - closed).det(), z).all_coeffs()[1:]
    sol = sp.solve(coeffs, [k1, k2], dict=True)[0]
    nil = closed.subs(sol)
    steps = next(n for n in range(1, 4) if (nil**n).is_zero_matrix)
    return sp.Tuple(sol[k1], sol[k2], steps)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    (a11, a12), (a21, inv22) = params
    a = np.array([[a11, a12], [a21, 1 / inv22]], dtype=float)
    b = np.array([[0.0], [1.0]])
    # Ackermann's formula for desired polynomial z^2: K = [0 1] C^{-1} A^2.
    ctrb = np.hstack([b, a @ b])
    gains = np.array([[0.0, 1.0]]) @ np.linalg.inv(ctrb) @ (a @ a)
    closed = a - b @ gains
    steps = next(n for n in range(1, 4) if np.allclose(np.linalg.matrix_power(closed, n), 0))
    assert not np.allclose(closed, 0) or steps == 1
    assert numbers_match(np.linalg.norm(np.linalg.matrix_power(closed, 2)), 0.0, atol=1e-12, rtol=0)
    return (float(gains[0, 0]), float(gains[0, 1]), steps)
