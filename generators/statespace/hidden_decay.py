"""Detectability of an unseen stable mode. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Detectability of an unseen stable mode",
    "family": "hidden-decay",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "unobservable": "Only the specified mode is unseen.",
    "asymptotically": "All estimation errors must tend to zero.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A continuous-time LTI plant has one unobservable mode, a simple pole at "
        f"minus {n} per second. Every other mode is observable. With exact "
        f"measurements and a known input, is the pair detectable, so an observer can "
        f"asymptotically eliminate every initial estimation error? Answer true or "
        f"false.",
        n,
    )


def solve_symbolic(n):
    return -n < 0


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    # Observable modes can be assigned; check a canonical error realization.
    flow = expm(np.diag([-1.0, -n]))
    assert numbers_match(flow[1, 1], np.exp(-n), rtol=0, atol=1e-12)
    return bool(max(abs(np.linalg.eigvals(flow))) < 1)
