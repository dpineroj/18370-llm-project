"""Peak sensitivity magnitude of a type-1 loop.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Sensitivity function peak",
    "family": "sensitivity-peak-type1",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {"unity negative feedback": "S = 1/(1+L)", "4 significant figures": "rounded answer"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A unity negative feedback loop has loop transfer function $L(s)=\dfrac{4}{s(s+2)}$. "
        r"The sensitivity function is $S(s)=1/(1+L(s))$. Find the peak sensitivity "
        r"$M_s=\max_{\omega\geq 0}|S(j\omega)|$. Give $M_s$ to 4 significant figures.",
        (4, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a = params
    w = sp.Symbol("w", positive=True)
    s = sp.I * w
    mag2 = sp.simplify(sp.Abs(s * (s + a) / (s**2 + a * s + k)) ** 2)
    crit = [r for r in sp.solve(sp.diff(mag2, w), w) if r.is_real and r > 0]
    return sp.sqrt(max(mag2.subs(w, r) for r in crit))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import minimize_scalar

    from verify._lib.answer import numbers_match

    k, a = params

    def mag(w):
        s = 1j * w
        return abs(1 / (1 + k / (s * (s + a))))

    grid = np.linspace(1e-3, 50, 200001)
    i = int(np.argmax([mag(w) for w in grid[::50]])) * 50
    res = minimize_scalar(
        lambda w: -mag(w),
        bounds=(grid[max(i - 50, 0)], grid[i + 50]),
        method="bounded",
        options={"xatol": 1e-12},
    )
    assert numbers_match(mag(1e6), 1.0, atol=1e-6, rtol=0)
    return -res.fun
