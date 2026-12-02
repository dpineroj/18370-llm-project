"""Value of a first-order response to a delayed step at a later time, exact.

Conventions: config/conventions.md.

G = a/(s + a), u = H(t - t0): y(t) = 1 - e^{-a (t - t0)} for t >= t0 (time-shift property).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Time shifts in the Laplace domain",
    "family": "delayed-step-response-value",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"initially at rest": "initially at rest"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, t0 = rng.choice([1, 2, 3]), rng.choice([1, 2])
    t1 = t0 + rng.choice([1, 2])
    g = "\\dfrac{1}{s+1}" if a == 1 else f"\\dfrac{{{a}}}{{s+{a}}}"
    prompt = (
        f"The system $G(s)={g}$, initially at rest, receives a unit step applied at $t={t0}$ s "
        f"($u(t)=1$ for $t\\geq{t0}$ and $0$ before). Give the exact value of the output at "
        f"$t={t1}$ s."
    )
    return prompt, (a, t0, t1)


def solve_symbolic(params):
    import sympy as sp

    a, t0, t1 = params
    s, t = sp.symbols("s t", positive=True)
    y = sp.inverse_laplace_transform(a / (s + a) * sp.exp(-t0 * s) / s, s, t)
    return sp.simplify(y.subs(t, t1))


def solve_numeric(params):
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a, t0, t1 = params
    sol = solve_ivp(lambda t, x: [-a * x[0] + a * (1.0 if t >= t0 else 0.0)], (0, t1), [0.0],
                    rtol=1e-12, atol=1e-14, max_step=1e-3)
    expr = 1 - sp.exp(-a * (t1 - t0))
    assert numbers_match(float(sol.y[0, -1]), float(expr), rtol=1e-8, atol=0)
    return expr
