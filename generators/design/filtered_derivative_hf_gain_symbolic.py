"""High-frequency gain of a PD/PID controller with a filtered derivative, symbolic.

Conventions: config/conventions.md.

kp + kd s/(tau s + 1) (+ ki/s): as w -> inf, kd j w/(tau j w + 1) -> kd/tau and ki/(j w) -> 0,
so |C| -> kp + kd/tau.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Derivative filtering",
    "family": "filtered-derivative-hf-gain-symbolic",
    "axis_a": "A8",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"high-frequency gain": "high-frequency gain"}


def render(seed):
    assert isinstance(seed, int)
    pid = Random(seed).randrange(2) == 1
    c = ("k_{p}+\\dfrac{k_{i}}{s}+\\dfrac{k_{d}s}{\\tau s+1}" if pid
         else "k_{p}+\\dfrac{k_{d}s}{\\tau s+1}")
    kind, names = ("PID", "$k_{p}$, $k_{i}$, $k_{d}$ and $\\tau$") if pid else (
        "PD", "$k_{p}$, $k_{d}$ and $\\tau$")
    prompt = (
        f"A {kind} controller with a filtered derivative, $C(s)={c}$ (all parameters "
        "positive), is used to limit noise amplification. Give its high-frequency gain "
        f"$\\lim_{{\\omega\\to\\infty}}|C(j\\omega)|$ as an expression in {names}."
    )
    return prompt, pid


def solve_symbolic(pid):
    import sympy as sp

    s, kp, ki, kd, tau = sp.symbols("s k_p k_i k_d tau", positive=True)
    c = kp + kd * s / (tau * s + 1) + (ki / s if pid else 0)
    return sp.simplify(sp.limit(c, s, sp.oo))


def solve_numeric(pid):
    import sympy as sp

    from verify._lib.answer import numbers_match

    kp, kd, tau = sp.symbols("k_p k_d tau", positive=True)
    expr = kp + kd / tau
    for kpv, kiv, kdv, tv in ((2.0, 1.0, 0.5, 0.01), (0.3, 4.0, 2.0, 0.2)):
        w = 1e9
        c = kpv + kdv * 1j * w / (tv * 1j * w + 1) + (kiv / (1j * w) if pid else 0)
        assert numbers_match(abs(c), float(expr.subs({kp: kpv, kd: kdv, tau: tv})), rtol=1e-6,
                             atol=0)
    return expr
