"""True/false: derivative-on-measurement and the derivative kick under a reference step.

Conventions: config/conventions.md.

D on error: u contains kd d(r - y)/dt, and a step in r gives kd delta(t) (kick). D on y: u has
-kd dy/dt, and y is continuous for a strictly proper plant, so no impulse (true). The claim that
D on y also changes the closed-loop poles is false: the characteristic polynomial is the same.
"""

META = {
    "target_section": "q2",
    "topic": "Derivative kick",
    "family": "derivative-kick-claim",
    "axis_a": "A8",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"derivative term": "derivative term"}

CLAIMS = (
    ("kick", "removes the impulse-like spike (derivative kick) in the control signal at the "
             "moment of the step"),
    ("poles", "changes the closed-loop poles"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        "Claim: in a PID loop around a strictly proper plant, applying the derivative term to "
        "the measured output $y$ instead of to the error $e=r-y$ (with the same gains) "
        f"{text}. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s, kp, ki, kd = sp.symbols("s k_p k_i k_d", positive=True)
    p = 1 / (s**2 + 3 * s + 2)
    # U/R for D on error vs D on output (P and I act on the error in both).
    c_err = kp + ki / s + kd * s
    u_err = sp.cancel(c_err / (1 + c_err * p))
    u_out = sp.cancel((kp + ki / s) / (1 + c_err * p))
    if key == "poles":
        return sp.simplify(sp.fraction(u_err)[1] - sp.fraction(u_out)[1]) != 0
    # A step R = 1/s has an impulse in u iff U(s) = (U/R)/s tends to a nonzero constant at inf.
    imp_err = sp.limit(u_err / s, s, sp.oo)
    imp_out = sp.limit(u_out / s, s, sp.oo)
    return bool(imp_err != 0 and imp_out == 0)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    # P = 1/(s^2 + 3s + 2); kp = 2, ki = 1, kd = 1. With C = (kd s^2 + kp s + ki)/s:
    # U/R (D on e) = num_c * den_p / (s den_p + num_c num_p); (D on y) uses kp s + ki on top.
    den_p, num_p = np.array([1.0, 3.0, 2.0]), np.array([1.0])
    num_c = np.array([1.0, 2.0, 1.0])
    char = np.polyadd(np.polymul([1.0, 0.0], den_p), np.polymul(num_c, num_p))
    top_err = np.polymul(num_c, den_p)
    top_out = np.polymul([2.0, 1.0], den_p)
    assert numbers_match(float(len(char) - 1), 3.0, rtol=0, atol=0)
    if key == "poles":
        # D on y: s den_p y + (kp s + ki) num_p y + kd s^2 num_p y = (kp s + ki) num_p r.
        char_y = np.polyadd(np.polyadd(np.polymul([1.0, 0.0], den_p),
                                       np.polymul([2.0, 1.0], num_p)),
                            np.polymul([1.0, 0.0, 0.0], num_p))
        same = np.allclose(np.sort_complex(np.roots(char)), np.sort_complex(np.roots(char_y)))
        return not same
    # A unit step gives an impulse in u iff |U/R(jw)| grows without bound as w -> infinity.
    w = np.array([1e3, 1e4])
    g_err = np.abs(np.polyval(top_err, 1j * w) / np.polyval(char, 1j * w))
    g_out = np.abs(np.polyval(top_out, 1j * w) / np.polyval(char, 1j * w))
    return bool(g_err[1] > 5 * g_err[0] and g_out[1] < 1.01 * g_out[0])
