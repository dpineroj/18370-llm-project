"""Phase margin of a delayed second-order loop, 4 significant figures, sandwiched context.

Conventions: config/conventions.md. Q3 style S (sandwich: unneeded context, data, context, ask).
"""

META = {
    "target_section": "q3",
    "topic": "Phase margin with time delay",
    "family": "delay-margin-sandwich",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "phase margin": "180 deg plus the loop phase at the gain crossover",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A remotely operated pan stage is controlled over a wireless link whose "
        r"radio uses a $2.4$ GHz carrier, and the stage motor has a $100{:}1$ "
        r"gearbox; none of these details enter the model below. With time in "
        r"seconds, the loop transfer function including the network delay is "
        r"$L(s)=\dfrac{8\,e^{-0.1s}}{(s+1)(s+2)}$, closed with unity negative "
        r"feedback, and it has a single gain crossover. Over a wired link the same "
        r"loop has no delay, and a slower radio mode adds $0.3$ s of delay instead, "
        r"but neither of those configurations is the one asked about; the "
        r"operators require a phase margin of at least $30^\circ$. For the loop "
        r"with the $0.1$ s delay given above, compute the phase margin in degrees, "
        r"$180^\circ+\angle L(j\omega_c)$ with the phase taken continuously from "
        r"$0^\circ$ at zero frequency, to 4 significant figures.",
        (8, (1, 2), 0.1),
    )


def solve_symbolic(params):
    import sympy as sp

    k, (a, b), delay = params
    x = sp.Symbol("x", positive=True)  # x = w^2
    roots = [r for r in sp.Poly((x + a**2) * (x + b**2) - k**2, x).nroots() if r.is_real and r > 0]
    assert len(roots) == 1
    w = sp.sqrt(roots[0])
    return 180 - sp.deg(sp.atan(w / a) + sp.atan(w / b) + sp.nsimplify(delay) * w)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    k, (a, b), delay = params

    def loop(w):
        return k * np.exp(-1j * delay * w) / ((1j * w + a) * (1j * w + b))

    wc = brentq(lambda w: abs(loop(w)) - 1, 1e-3, 100, xtol=1e-15)
    grid = np.linspace(1e-4, wc, 200001)
    phase = np.unwrap(np.angle(loop(grid)))
    assert numbers_match(phase[0], 0.0, atol=1e-3, rtol=0)
    return 180 + np.degrees(phase[-1])
