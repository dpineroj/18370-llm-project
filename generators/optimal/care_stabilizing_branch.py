"""Stabilizing Riccati solution with a state-control cross term (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Stabilizing Riccati solution with a state-control cross term",
    family="care-stabilizing-branch", axis_a="A8", axis_b="B5",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"u=-": "gain sign"}


def render(seed):
    rng = Random(seed)
    p = rng.randint(3, 8)
    n = rng.randint(1, p-1)
    k = rng.randint(p, p+4)
    q = k*k-2*p+2*n
    return (
        r"A double integrator obeys $\dot x=v$, $\dot v=u$. Minimize "
        rf"$J=\int_0^\infty ({p*p}x^2+{q}v^2+{2*n}xu+u^2)\,dt$ "
        r"over stabilizing state feedback, for every initial state. Write the "
        r"optimal law as $u=-k_x x-k_v v$. Give $k_v$ as one integer.",
        (p*p, q, n)
    )


def solve_symbolic(params):
    import sympy as sp

    qx, qv, n = params
    assert qx > n*n and qv > 0
    # For value x'Px, CARE gives (P12+n)^2=qx and P22^2=qv+2P12.
    # Hurwitz characteristic s^2+P22*s+(P12+n) selects both positive roots.
    return sp.sqrt(qv+2*(sp.sqrt(qx)-n))


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import solve_continuous_are
    from verify._lib.answer import numbers_match

    qx, qv, n = params
    a = np.array([[0., 1.], [0., 0.]])
    b = np.array([[0.], [1.]])

    def velocity_gain(cross):
        # Complete the square with input u+cross*x.
        shift = np.array([[cross, 0.]])
        p = solve_continuous_are(a-b@shift, b, np.diag([qx-cross**2, qv]), [[1.]])
        gain = b.T@p+shift
        assert max(np.linalg.eigvals(a-b@gain).real) < 0
        return gain[0, 1]

    result = velocity_gain(n)
    assert not numbers_match(result, velocity_gain(-n), rtol=1e-8, atol=1e-9)
    return result
