"""State-feedback gains for an unstable third-order companion-form plant, sandwiched context.

Conventions: config/conventions.md. Q3 style S (sandwich: unneeded context, data, context, ask).
"""

META = {
    "target_section": "q3",
    "topic": "State feedback by pole placement",
    "family": "companion-gain-sandwich",
    "axis_a": "A7",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "state feedback": "u = -k1 x1 - k2 x2 - k3 x3",
    "ordered triple": "answer format (a, b, c)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A magnetic levitation rig uses an electromagnet driven by a $48$ V "
        r"amplifier and a Hall-effect position sensor, and the steel ball has a "
        r"mass of $30$ g; none of these details enter the model below. In "
        r"normalized units the linearized model is $\dot x_1=x_2$, "
        r"$\dot x_2=x_3$, $\dot x_3=2x_1+x_2-2x_3+u$, with state feedback "
        r"$u=-k_1x_1-k_2x_2-k_3x_3$. An earlier controller placed all three "
        r"closed-loop eigenvalues at $-2$ and was abandoned because it saturated "
        r"the amplifier, and an observer for this rig is designed separately. "
        r"For closed-loop eigenvalues exactly $-1$, $-2$ and $-3$, report the "
        r"ordered triple $(k_1,k_2,k_3)$. Give exact values.",
        ((2, 1, -2), (1, 2, 3)),
    )


def solve_symbolic(params):
    import sympy as sp

    (a0, a1, a2), poles = params
    s, k1, k2, k3 = sp.symbols("s k1 k2 k3")
    a = sp.Matrix([[0, 1, 0], [0, 0, 1], [a0, a1, a2]])
    b = sp.Matrix([0, 0, 1])
    closed = a - b * sp.Matrix([[k1, k2, k3]])
    char = sp.Poly((s * sp.eye(3) - closed).det(), s).all_coeffs()
    target = sp.Poly(sp.prod([s + p for p in poles]), s).all_coeffs()
    sol = sp.solve([x - y for x, y in zip(char, target, strict=True)], [k1, k2, k3], dict=True)[0]
    return sp.Tuple(sol[k1], sol[k2], sol[k3])


def solve_numeric(params):
    import numpy as np
    from scipy.signal import place_poles

    from verify._lib.answer import numbers_match

    (a0, a1, a2), poles = params
    a = np.array([[0, 1, 0], [0, 0, 1], [a0, a1, a2]], dtype=float)
    b = np.array([[0.0], [0.0], [1.0]])
    gain = place_poles(a, b, [-p for p in poles]).gain_matrix
    eig = np.sort(np.linalg.eigvals(a - b @ gain).real)
    assert numbers_match(eig[0], -max(poles), atol=1e-8, rtol=0)
    return tuple(float(x) for x in gain[0])
