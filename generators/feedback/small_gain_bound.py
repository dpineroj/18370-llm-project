"""Small-gain robustness bound for a stable loop.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Small-gain theorem",
    "family": "small-gain-robust-bound",
    "axis_a": "A10",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "small-gain": "loop gain norm product below one guarantees stability",
    "H-infinity norm": "peak magnitude over all frequencies",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A stable plant $G(s)=\dfrac{2}{s+1}$ is connected in feedback with an unknown stable "
        r"linear block $\Delta$. By the small-gain theorem, the loop is stable for every such "
        r"$\Delta$ whose H-infinity norm (peak gain over frequency) is strictly less than a bound "
        r"$\gamma$. Give the largest bound $\gamma$ that this small-gain "
        r"argument guarantees, exactly.",
        (2, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a = params
    w = sp.Symbol("w", nonnegative=True)
    mag = sp.Abs(k / (sp.I * w + a))
    peak = sp.maximum(sp.sqrt(sp.simplify(mag**2)), w, sp.Interval(0, sp.oo))
    return 1 / peak


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    k, a = params
    w = np.concatenate([[0.0], np.logspace(-6, 6, 200001)])
    peak = max(abs(k / (1j * w + a)))
    assert numbers_match(peak, abs(k / a), atol=1e-9, rtol=0)
    return 1 / peak
