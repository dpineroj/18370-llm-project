"""True/false: does a sensor delay or a sensor gain change the step error of a type-1 loop?

Conventions: config/conventions.md.

Y/R = G/(1 + G H). With G having a free integrator, Y/R -> 1/H(0). A pure delay has H(0) = 1, so
the step error stays 0 (claim "changes" false). A static sensor gain h != 1 gives Y/R -> 1/h,
so the error 1 - 1/h != 0 (claim true).
"""

META = {
    "target_section": "q2",
    "topic": "Sensor dynamics and steady-state error",
    "family": "sensor-delay-error-claim",
    "axis_a": "A3",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"sensor path": "sensor path"}

CLAIMS = (("delay", "a pure time delay $e^{-sT}$ ($T>0$)"),
          ("gain", "a static sensor gain of $2$ (the sensor reports $2y$)"))


def render(seed):
    assert isinstance(seed, int)
    key, what = CLAIMS[seed % 2]
    prompt = (
        f"Claim: inserting {what} in the sensor path of a stable negative-feedback loop whose "
        "forward path contains one free integrator (and the reference is compared with the "
        "sensor output) changes the steady-state error $r-y$ for a unit step reference, "
        "provided the loop stays stable. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s, t = sp.symbols("s T", positive=True)
    g = 4 / (s * (s + 2))
    h = sp.exp(-s * t) if key == "delay" else sp.Integer(2)
    err_new = sp.limit(1 - g / (1 + g * h), s, 0)
    err_old = sp.limit(1 - g / (1 + g), s, 0)
    return bool(sp.simplify(err_new - err_old) != 0)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    def cl(sv, h):
        g = 4 / (sv * (sv + 2))
        return g / (1 + g * h)

    sv = 1e-7
    h = np.exp(-sv * 0.3) if key == "delay" else 2.0
    err_new, err_old = 1 - cl(sv, h), 1 - cl(sv, 1.0)
    assert numbers_match(abs(err_old), 0.0, rtol=0, atol=1e-5)
    return bool(abs(err_new - err_old) > 1e-3)
