"""True/false claims about integral action and steady-state errors (verbal).

Conventions: config/conventions.md.

Stable unity-feedback loop, plant P(s) with no pole at the origin, controller C(s). Claims:
(i) with C = k_p + k_i/s (k_i != 0), the steady-state error to a constant reference is zero
(true); (ii) with C = k_p + k_d s, the steady-state error to a constant reference is zero for any
plant with nonzero finite DC gain (false); (iii) with integral action in C, a constant disturbance
added at the plant input produces zero steady-state output deviation (true); (iv) with integral
action in C, the steady-state error to a unit ramp reference is zero (false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Integral action and steady-state error",
    "family": "integral-action-steady-state-claims",
    "axis_a": "A8",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"closed loop is stable": "closed loop is stable"}

CLAIMS = (
    ("pi_step", "with $C(s)=k_{p}+k_{i}/s$ and $k_{i}\\neq 0$, the steady-state error to a "
                "constant reference is zero"),
    ("pd_step", "with $C(s)=k_{p}+k_{d}s$, the steady-state error to a constant reference is "
                "zero"),
    ("pi_dist", "with $C(s)=k_{p}+k_{i}/s$ and $k_{i}\\neq 0$, a constant disturbance added at "
                "the plant input causes zero steady-state change in the output"),
    ("pi_ramp", "with $C(s)=k_{p}+k_{i}/s$ and $k_{i}\\neq 0$, the steady-state error to a unit "
                "ramp reference is zero"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % len(CLAIMS)]
    plant = Random(seed).choice(["\\dfrac{2}{s+1}", "\\dfrac{5}{(s+1)(s+3)}",
                                 "\\dfrac{3}{s^{2}+2s+4}"])
    prompt = (
        f"A plant $P(s)={plant}$ is controlled in unity negative feedback by a controller "
        "$C(s)$, and the gains are such that the closed loop is stable. Claim: "
        f"{text}. Is the claim true or false? Answer true or false."
    )
    return prompt, (key, plant)


def _plant(plant):
    import sympy as sp

    s = sp.Symbol("s")
    return {"\\dfrac{2}{s+1}": 2 / (s + 1), "\\dfrac{5}{(s+1)(s+3)}": 5 / ((s + 1) * (s + 3)),
            "\\dfrac{3}{s^{2}+2s+4}": 3 / (s**2 + 2 * s + 4)}[plant]


def solve_symbolic(params):
    import sympy as sp

    key, plant = params
    s = sp.Symbol("s")
    kp, ki, kd = sp.symbols("k_p k_i k_d", positive=True)
    p = _plant(plant)
    if key == "pd_step":
        c = kp + kd * s
        err = sp.limit(s * (1 / s) / (1 + p * c), s, 0)
        return bool(sp.simplify(err) == 0)
    c = kp + ki / s
    if key == "pi_step":
        return bool(sp.simplify(sp.limit(s * (1 / s) / (1 + p * c), s, 0)) == 0)
    if key == "pi_dist":
        return bool(sp.simplify(sp.limit(s * (1 / s) * p / (1 + p * c), s, 0)) == 0)
    return bool(sp.simplify(sp.limit(s * (1 / s**2) / (1 + p * c), s, 0)) == 0)


def solve_numeric(params):
    import numpy as np
    from scipy.signal import lsim

    from verify._lib.answer import numbers_match

    key, plant = params
    import sympy as sp

    s = sp.Symbol("s")
    num, den = (np.array(sp.Poly(x, s).all_coeffs(), dtype=float)
                for x in sp.fraction(sp.cancel(_plant(plant))))
    kp, ki, kd = 2.0, 1.0, 0.5
    # Independent route: simulate a concrete stable loop with these gains.
    if key == "pd_step":
        cn, cd = np.array([kd, kp]), np.array([1.0])
    else:
        cn, cd = np.array([kp, ki]), np.array([1.0, 0.0])
    ln, ld = np.polymul(cn, num), np.polymul(cd, den)
    cl_den = np.polyadd(ld, ln)
    assert np.all(np.roots(cl_den).real < 0)
    t = np.linspace(0, 200, 200001)
    if key == "pi_dist":
        sys_num, inp = np.polymul(num, cd), np.ones_like(t)
    else:
        sys_num = np.polysub(cl_den, ln)
        inp = t if key == "pi_ramp" else np.ones_like(t)
    _, out, _ = lsim((sys_num, cl_den), inp, t)
    final = float(out[-1])
    return bool(numbers_match(final, 0.0, rtol=0, atol=1e-6))
