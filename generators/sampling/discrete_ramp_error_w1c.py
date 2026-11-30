"""Steady-state ramp error of a type-1 sampled loop.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Discrete steady-state error",
    "family": "discrete-ramp-error-w1c",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e[k] = r[k] - y[k]",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A sampled loop with period $T=0.1$ s has $L(z)=\dfrac{0.5}{z-1}$ in unity negative "
        r"feedback. The reference is the sampled unit ramp $r[k]=kT$ (one unit per second). "
        r"Give the steady-state error exactly.",
        (0.5, 0.1),
    )


def solve_symbolic(params):
    import sympy as sp

    k, t = (sp.nsimplify(x) for x in params)
    z = sp.Symbol("z")
    loop = k / (z - 1)
    kv = sp.limit((z - 1) * loop / t, z, 1)
    assert abs(1 - k) < 1
    return 1 / kv


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    k, t = params
    y = 0.0
    errs = []
    for n in range(400):
        e = n * t - y
        errs.append(e)
        y = y + k * e  # y[n+1] = y[n] + k e[n]
    assert numbers_match(errs[-1], errs[-2], atol=1e-12, rtol=0)
    return errs[-1]
