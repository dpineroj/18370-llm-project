"""True/false claims about Lyapunov's indirect method (linearization).

Conventions: config/conventions.md.

Claims: (i) all Jacobian eigenvalues with negative real part imply local asymptotic stability
(true); (ii) one eigenvalue with positive real part implies instability (true); (iii) an
eigenvalue with zero real part and the rest negative lets linearization alone prove asymptotic
stability (false: xdot = x^3 vs xdot = -x^3 share the Jacobian 0).
"""

META = {
    "target_section": "q2",
    "topic": "Linearization and local stability",
    "family": "indirect-method-claims",
    "axis_a": "A10",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"Jacobian": "Jacobian"}

CLAIMS = (
    ("all_negative", "if every eigenvalue of the Jacobian at the equilibrium has negative real "
                     "part, the equilibrium is locally asymptotically stable"),
    ("one_positive", "if some eigenvalue of the Jacobian at the equilibrium has positive real "
                     "part, the equilibrium is unstable"),
    ("zero_real", "if one eigenvalue of the Jacobian at the equilibrium has zero real part and "
                  "all others have negative real parts, then the linearization alone proves the "
                  "equilibrium is asymptotically stable"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % len(CLAIMS)]
    prompt = (
        "Consider $\\dot x=f(x)$ with $f$ continuously differentiable and an equilibrium "
        f"$x^{{*}}$ with $f(x^{{*}})=0$. Claim: {text}. Is the claim true or false? Answer true "
        "or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    x = sp.Symbol("x", real=True)
    if key != "zero_real":
        return True  # Lyapunov's indirect method (Hartman-Grobman for hyperbolic equilibria)
    # Counterexample pair with identical Jacobian 0 but opposite stability.
    stable, unstable = -(x**3), x**3
    same_jacobian = sp.diff(stable, x).subs(x, 0) == sp.diff(unstable, x).subs(x, 0) == 0
    return not same_jacobian


def solve_numeric(key):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    if key == "zero_real":
        def escape(t, x):
            return abs(x[0]) - 1.0

        escape.terminal = True
        sol = solve_ivp(lambda t, x: [x[0] ** 3], (0, 1000), [0.1], events=escape)
        blew_up = abs(sol.y[0, -1]) >= 1.0 - 1e-6
        return not blew_up
    rng = np.random.default_rng(5)
    for _ in range(200):
        a = rng.normal(size=(2, 2))
        ev = np.linalg.eigvals(a)
        if key == "all_negative" and np.all(ev.real < -0.1):
            # Nonlinear perturbation x' = A x + |x|^2 stays near 0 from small x0.
            sol = solve_ivp(lambda t, x, a=a: a @ x + np.dot(x, x), (0, 200), [1e-3, -1e-3],
                            rtol=1e-9, atol=1e-13)
            assert numbers_match(float(np.max(np.abs(sol.y[:, -1]))), 0.0, rtol=0, atol=1e-6)
        if key == "one_positive" and np.max(ev.real) > 0.1:
            sol = solve_ivp(lambda t, x, a=a: a @ x - np.dot(x, x) * x, (0, 200),
                            [1e-3, 1e-3], rtol=1e-9, atol=1e-13)
            assert float(np.max(np.abs(sol.y[:, -1]))) > 1e-2
    return True
