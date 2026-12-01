"""BIBO decision for a difference equation whose pole may be cancelled by a numerator zero.

Conventions: config/conventions.md.

y[k] = p y[k-1] + u[k] + c1 u[k-1] + c2 u[k-2] at rest has H(z) = (z^2 + c1 z + c2)/(z (z - p)).
When z = p is a root of the numerator the input-output map is FIR (BIBO stable) even for |p| >= 1;
otherwise BIBO stability needs |p| < 1.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "BIBO stability of difference equations",
    "family": "difference-equation-cancellation-bibo-decision",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"BIBO stable": "BIBO stable"}

# (p, c1, c2)
CASES = (
    (1, 0, -1),
    (-1, 0, -1),
    (2, -2, 0),
    (1, 0, 1),
    (1, 1, 0),
    (-2, 0, -4),
    (2, -1, 0),
    (1, -1, 0),
)


def _sig(c, lag):
    if c == 0:
        return ""
    mag = "" if abs(c) == 1 else str(abs(c))
    return f"{'-' if c < 0 else '+'}{mag}u[k-{lag}]"


def render(seed):
    assert isinstance(seed, int)
    p, c1, c2 = CASES[Random(seed).randrange(len(CASES))]
    pt = {1: "", -1: "-"}.get(p, str(p))
    rhs = f"{pt}y[k-1]+u[k]{_sig(c1, 1)}{_sig(c2, 2)}"
    prompt = (
        f"The discrete-time system $y[k]={rhs}$ is at rest before $k=0$ (all past inputs and "
        "outputs are zero). Is the map from the input sequence $u$ to the output sequence $y$ "
        "BIBO stable? Answer true or false."
    )
    return prompt, (p, c1, c2)


def solve_symbolic(params):
    import sympy as sp

    p, c1, c2 = params
    z = sp.Symbol("z")
    h = sp.cancel((z**2 + c1 * z + c2) / (z * (z - p)))
    _, den = sp.fraction(h)
    return all(abs(r) < 1 for r in sp.Poly(den, z).all_roots())


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    p, c1, c2 = params
    n = 400
    u = np.zeros(n)
    u[0] = 1.0
    y = np.zeros(n)
    for k in range(n):
        y[k] = (p * y[k - 1] if k >= 1 else 0.0) + u[k]
        y[k] += c1 * u[k - 1] if k >= 1 else 0.0
        y[k] += c2 * u[k - 2] if k >= 2 else 0.0
    head, tail = np.abs(y[:200]).sum(), np.abs(y[200:]).sum()
    assert numbers_match(float(np.isfinite(y).all() or abs(p) > 1), 1.0, rtol=0, atol=0)
    # Absolutely summable impulse response: the tail contributes nothing.
    return bool(np.isfinite(tail) and tail <= 1e-9 * max(head, 1.0))
