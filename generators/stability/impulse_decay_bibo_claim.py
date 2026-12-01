"""True/false: does a decaying impulse response imply BIBO stability?

Conventions: config/conventions.md.

General LTI: false; h(t) = 1/(1 + t) tends to 0 but is not absolutely integrable, and the bounded
input u = 1 gives the unbounded output ln(1 + t). Rational proper G(s): true; h -> 0 forces every
pole into the open left half-plane, which makes h absolutely integrable.
"""

META = {
    "target_section": "q2",
    "topic": "BIBO stability and impulse responses",
    "family": "decaying-impulse-response-bibo-claim",
    "axis_a": "A4",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"BIBO stable": "BIBO stable"}

CLAIMS = (
    ("general", "every continuous-time LTI system whose impulse response satisfies "
                "$h(t)\\to0$ as $t\\to\\infty$ is BIBO stable"),
    ("rational", "every continuous-time LTI system with a proper rational transfer function "
                 "whose impulse response satisfies $h(t)\\to0$ as $t\\to\\infty$ is BIBO stable"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = f"Claim: {text}. Is the claim true or false? Answer true or false."
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    t = sp.Symbol("t", nonnegative=True)
    if key == "general":
        h = 1 / (1 + t)
        decays = sp.limit(h, t, sp.oo) == 0
        integrable = sp.integrate(sp.Abs(h), (t, 0, sp.oo)).is_finite
        return not (decays and not integrable)
    # Rational case: a mode t^m e^{pt} decays iff Re p < 0, and then it is integrable.
    p = sp.Symbol("p", negative=True)
    m = sp.Symbol("m", integer=True, nonnegative=True)
    mode = t**m * sp.exp(p * t)
    return bool(sp.integrate(mode.subs(m, 3), (t, 0, sp.oo)).is_finite)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    if key == "general":
        t = np.geomspace(1.0, 1e12, 200001)
        h = 1 / (1 + t)
        area = np.trapezoid(h, t)
        assert numbers_match(float(h[-1] < 1e-11), 1.0, rtol=0, atol=0)
        return bool(area < 20.0)
    t = np.linspace(0, 400, 400001)
    h = t**3 * np.exp(-0.2 * t)
    assert numbers_match(float(abs(h[-1]) < 1e-20), 1.0, rtol=0, atol=0)
    return bool(abs(np.trapezoid(h, t) - 6 / 0.2**4) < 1e-3 * 6 / 0.2**4)
