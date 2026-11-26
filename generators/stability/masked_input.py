"""Why a bounded experiment can mask instability. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Why a bounded experiment can mask instability",
    "family": "masked-input",
    "axis_a": "A4",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
    "choices": ["A", "B", "C"],
}
CONVENTIONS = {
    "zero initial state": "Causal zero-state experiment.",
    "BIBO": "Bounded output for every bounded input.",
}


def render(seed):
    n = Random(seed).randint(2, 5)
    assert n > 0
    return (
        f"In normalized continuous time, $G(s)=1/(s-{n})$ starts at zero initial state. "
        f"The input for $t\\geq0$ is $u(t)=1-2e^{{-{n}t}}$. Which explanation correctly "
        "assesses this experiment and BIBO stability? A: bounded response to this input "
        "proves stability. B: an unstable pole forces divergence for this particular input. "
        "C: this input suppresses the growing mode, but another bounded input excites it. "
        "Give only A, B, or C.",
        n,
    )


def solve_symbolic(n):
    # y=(exp(-nt)-1)/n solves y'=ny+u with y(0)=0.
    # For the unit step the solution is (exp(nt)-1)/n.
    import sympy as sp

    t = sp.Symbol("t", nonnegative=True)

    def response(signal):
        # Variation of constants, zero initial state.
        return sp.simplify(sp.exp(n * t) * sp.integrate(sp.exp(-n * t) * signal, (t, 0, t)))

    masked = response(1 - 2 * sp.exp(-n * t))
    witness = response(1)
    return (
        "C"
        if sp.limit(masked, t, sp.oo).is_finite and sp.limit(witness, t, sp.oo) == sp.oo
        else "B"
    )


def solve_numeric(n):
    import numpy as np
    from scipy.signal import residue

    from verify._lib.answer import numbers_match

    # Partial fractions for the measured experiment and the unit-step negative control.
    r, p, _ = residue([-1, n], np.polymul([1, -n], np.polymul([1, 0], [1, n])))
    r_step, p_step, _ = residue([1], np.polymul([1, -n], [1, 0]))
    masked = numbers_match(r[np.argmax(p)], 0, atol=1e-12, rtol=0)
    return "C" if masked and abs(r_step[np.argmax(p_step)]) > 0 else "B"
