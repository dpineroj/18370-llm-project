"""Stability with a one-tick velocity measurement delay. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Stability with a one-tick velocity measurement delay",
    "family": "delayed-velocity-feedback",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"old measurement": "Use precisely the previous sampled state."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized sampled speed regulator obeys $v[k+1]=v[k]+u[k]$. Its "
        f"calibrated sensor gives $y[k]={n}v[k]$. The digital firmware applies "
        f"the old measurement $u[k]=-y[k-1]/{n}$ with arbitrary initial "
        "$v[-1],v[0]$. True or false: every trajectory tends to zero since "
        "immediate feedback at this calibrated gain would be deadbeat. Answer "
        "true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    z = sp.Symbol("z")
    poly = z * z - z + 1
    return all(bool(sp.Abs(r) < 1) for r in sp.solve(poly, z))


def solve_numeric(n):
    from functools import partial

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    history = [0.0, 1.0]
    for _ in range(6):
        history.append(history[-1] - n * history[-2] / n)
    periodic = close(history[0], history[-2]) and close(history[1], history[-1])
    return not periodic
