"""True/false: does the Luenberger observer error depend on the plant input?

Conventions: config/conventions.md.

e = x - xhat: edot = Ax + Bu - A xhat - Bu - L C (x - xhat) = (A - LC) e, independent of u (true).
"The error converges only if u = 0" is therefore false.
"""

META = {
    "target_section": "q2",
    "topic": "Observer error dynamics",
    "family": "observer-error-input-claim",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"Luenberger observer": "Luenberger observer"}

CLAIMS = (("any", "obeys $\\dot e=(A-LC)e$ whatever the input $u(t)$ is"),
          ("zero", "converges to zero for a stable $A-LC$ only if the input $u(t)$ is identically "
                   "zero"))


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        "Claim: for a full-order Luenberger observer $\\dot{\\hat x}=A\\hat x+Bu+L(y-C\\hat x)$ "
        "of the exactly known plant $\\dot x=Ax+Bu$, $y=Cx$, the estimation error "
        f"$e=x-\\hat x$ {text}. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    n = 2
    a = sp.Matrix(n, n, sp.symbols("a0:4"))
    b = sp.Matrix(n, 1, sp.symbols("b0:2"))
    c = sp.Matrix(1, n, sp.symbols("c0:2"))
    lg = sp.Matrix(n, 1, sp.symbols("l0:2"))
    x = sp.Matrix(n, 1, sp.symbols("x0:2"))
    xh = sp.Matrix(n, 1, sp.symbols("h0:2"))
    u = sp.Symbol("u")
    edot = (a * x + b * u) - (a * xh + b * u + lg * (c * x - c * xh))
    indep = sp.simplify(edot - (a - lg * c) * (x - xh)) == sp.zeros(n, 1)
    return bool(indep) if key == "any" else not bool(indep)


def solve_numeric(key):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a = np.array([[0.0, 1.0], [-2.0, -0.5]])
    b = np.array([0.0, 1.0])
    c = np.array([1.0, 0.0])
    lg = np.array([5.0, 6.0])

    def rhs(t, z):
        x, xh = z[:2], z[2:]
        u = 3 * np.sin(2 * t) + 1
        return np.concatenate([a @ x + b * u, a @ xh + b * u + lg * (c @ x - c @ xh)])

    sol = solve_ivp(rhs, (0, 20), [1.0, -1.0, 0.0, 0.0], rtol=1e-10, atol=1e-12)
    err = np.linalg.norm(sol.y[:2, -1] - sol.y[2:, -1])
    assert numbers_match(float(np.isfinite(err)), 1.0, rtol=0, atol=0)
    converges = err < 1e-6
    return bool(converges) if key == "any" else not converges
