"""True/false: is the describing function of a nonlinearity real (no phase shift)?

Conventions: config/conventions.md.

For a memoryless odd f, the cosine Fourier coefficient int f(A sin th) cos th dth vanishes, so N(A)
is real (true). A nonlinearity with memory such as a relay with hysteresis has a nonzero cosine
coefficient, so "every nonlinearity, including hysteresis" is false.
"""

META = {
    "target_section": "q2",
    "topic": "Describing functions",
    "family": "describing-function-phase-claim",
    "axis_a": "A10",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"describing function": "describing function"}

CLAIMS = (
    ("odd", "the describing function of every memoryless, odd, static nonlinearity (such as "
            "saturation or a dead zone) is real-valued, so it introduces no phase shift"),
    ("hyst", "the describing function of every nonlinearity, including a relay with "
             "hysteresis, is real-valued, so it introduces no phase shift"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        f"Claim: {text}. Here the describing function is the complex ratio of the fundamental "
        "component of the output to a sinusoidal input. Is the claim true or false? Answer true "
        "or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    th = sp.Symbol("theta", real=True)
    amp = sp.Integer(2)
    if key == "odd":
        # Odd memoryless test cases: cubic and a smooth odd polynomial; cosine coefficient is 0.
        for f in (lambda x: x**3, lambda x: x - x**5 / 7):
            a1 = sp.integrate(f(amp * sp.sin(th)) * sp.cos(th), (th, 0, 2 * sp.pi))
            assert sp.simplify(a1) == 0
        return True
    # Relay with hysteresis h < A: output +1 for th in (th0, pi + th0), else -1, th0 = asin(h/A).
    th0 = sp.asin(sp.Rational(1, 2))
    a1 = (sp.integrate(sp.cos(th), (th, th0, sp.pi + th0))
          - sp.integrate(sp.cos(th), (th, sp.pi + th0, 2 * sp.pi + th0))) / sp.pi
    return sp.simplify(a1) == 0


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    th = np.linspace(0, 2 * np.pi, 400001)[:-1]
    x = 2.0 * np.sin(th)
    if key == "odd":
        sat = np.clip(x, -1, 1)
        dead = np.sign(x) * np.maximum(np.abs(x) - 0.5, 0)
        for out in (sat, dead):
            assert numbers_match(float(2 * np.mean(out * np.cos(th))), 0.0, rtol=0, atol=1e-6)
        return True
    # Hysteretic relay: switches up when x rises through +1, down when it falls through -1.
    out = np.where((th >= np.arcsin(0.5)) & (th < np.pi + np.arcsin(0.5)), 1.0, -1.0)
    a1 = 2 * np.mean(out * np.cos(th))
    return bool(abs(a1) < 1e-6)
