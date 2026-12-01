"""True/false claims about the frequency-domain effect of individual PID terms.

Conventions: config/conventions.md.

C(s) = k_p + k_i/s + k_d s. Claims: derivative raises high-frequency gain (|C(jw)| -> oo as
w -> oo when k_d > 0): true. Integral term contributes phase lag (arg(k_i/(jw)) = -90 deg): true.
Integral term raises the controller gain at high frequency: false (k_i/w -> 0). Derivative term
contributes phase lag: false (it contributes +90 deg).
"""

META = {
    "target_section": "q2",
    "topic": "Effects of PID terms",
    "family": "pid-term-frequency-claims",
    "axis_a": "A8",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"$C(s)=k_{p}+k_{i}/s+k_{d}s$": "$C(s)=k_{p}+k_{i}/s+k_{d}s$"}

CLAIMS = (
    ("d_gain", "with $k_{d}>0$, the derivative term makes $|C(j\\omega)|$ grow without bound as "
               "$\\omega\\to\\infty$, so it amplifies high-frequency measurement noise"),
    ("i_lag", "with $k_{i}>0$, the integral term $k_{i}/s$ contributes a phase of $-90^{\\circ}$ "
              "at every frequency $\\omega>0$"),
    ("i_hf", "with $k_{i}>0$, the integral term makes $|C(j\\omega)|$ grow without bound as "
             "$\\omega\\to\\infty$"),
    ("d_lag", "with $k_{d}>0$, the derivative term $k_{d}s$ contributes a phase of $-90^{\\circ}$ "
              "at every frequency $\\omega>0$"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % len(CLAIMS)]
    prompt = (
        "A PID controller is $C(s)=k_{p}+k_{i}/s+k_{d}s$ with nonnegative gains. Claim: "
        f"{text}. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    w = sp.Symbol("w", positive=True)
    kp, ki, kd = sp.symbols("k_p k_i k_d", positive=True)
    if key == "d_gain":
        return sp.limit(sp.Abs(kp + ki / (sp.I * w) + kd * sp.I * w), w, sp.oo) == sp.oo
    if key == "i_hf":
        return sp.limit(sp.Abs(ki / (sp.I * w)), w, sp.oo) == sp.oo
    term = ki / (sp.I * w) if key == "i_lag" else kd * sp.I * w
    return bool(sp.simplify(sp.arg(term) + sp.pi / 2) == 0)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    w = np.geomspace(1e-3, 1e6, 1001)
    kp, ki, kd = 2.0, 3.0, 0.5
    if key == "d_gain":
        mag = np.abs(kp + ki / (1j * w) + kd * 1j * w)
        return bool(mag[-1] > 1e5 and mag[-1] > mag[-100])
    if key == "i_hf":
        return bool(np.abs(ki / (1j * w))[-1] > 1.0)
    phase = np.degrees(np.angle(ki / (1j * w) if key == "i_lag" else kd * 1j * w))
    return bool(numbers_match(float(np.max(np.abs(phase + 90))), 0.0, rtol=0, atol=1e-9))
