"""Terminal velocity and time constant of a damped mass.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "First-order mechanical model",
    "family": "mass-damper-terminal-velocity",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"ordered pair": "answer format (a, b)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A $2$ kg cart moving on a level track is pushed by a constant force "
        r"of $3$ N and resisted "
        r"by viscous friction $0.5\,v$ N, where $v$ is its velocity in m/s. Starting from rest, "
        r"report the ordered pair $(a,b)$ where $a$ is the terminal velocity in m/s and $b$ is the "
        r"time constant of the velocity response in seconds. Give exact values.",
        (2, 0.5, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    m, b, f = (sp.nsimplify(x) for x in params)
    return sp.Tuple(f / b, m / b)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    m, b, f = params
    # Steady state from the force balance, time constant from the state matrix eigenvalue.
    final = brentq(lambda v: f - b * v, 0, 1e3, xtol=1e-14)
    tau = -1 / np.linalg.eigvals(np.array([[-b / m]]))[0].real
    assert numbers_match(final * b, f, atol=1e-12, rtol=0)
    return (final, tau)
