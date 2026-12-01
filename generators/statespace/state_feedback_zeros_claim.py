"""True/false: does state feedback u = -Kx + r change the zeros from r to y?

Conventions: config/conventions.md.

C (sI - A + BK)^{-1} B has the same numerator as C (sI - A)^{-1} B for SISO systems (state feedback
moves poles, not zeros), so "leaves the zeros unchanged" is true and "can move the zeros" is false.
"""

META = {
    "target_section": "q2",
    "topic": "State feedback and transfer-function zeros",
    "family": "state-feedback-zeros-claim",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"u=-Kx+r": "u=-Kx+r"}

CLAIMS = (
    ("keeps", "the state feedback $u=-Kx+r$ can move the closed-loop poles but leaves the zeros "
              "of the transfer function from $r$ to $y$ unchanged"),
    ("moves", "a suitable state feedback $u=-Kx+r$ can place the zeros of the transfer function "
              "from $r$ to $y$ at arbitrary locations, just as it can place the poles"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        "Consider a controllable single-input single-output system $\\dot x=Ax+Bu$, $y=Cx$. "
        f"Claim: {text}. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s = sp.Symbol("s")
    k1, k2, k3 = sp.symbols("k1 k2 k3")
    a = sp.Matrix([[0, 1, 0], [0, 0, 1], [-6, -11, -6]])
    b = sp.Matrix([0, 0, 1])
    c = sp.Matrix([[2, 3, 1]])
    kk = sp.Matrix([[k1, k2, k3]])
    num_cl = sp.fraction(sp.cancel((c * (s * sp.eye(3) - a + b * kk).adjugate() * b)[0]))[0]
    num_ol = sp.fraction(sp.cancel((c * (s * sp.eye(3) - a).adjugate() * b)[0]))[0]
    unchanged = sp.simplify(num_cl - num_ol) == 0
    return unchanged if key == "keeps" else not unchanged


def solve_numeric(key):
    import numpy as np
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    rng = np.random.default_rng(3)
    a = rng.normal(size=(3, 3))
    b = rng.normal(size=(3, 1))
    c = rng.normal(size=(1, 3))
    num0, _ = ss2tf(a, b, c, np.zeros((1, 1)))
    for _ in range(5):
        k = rng.normal(size=(1, 3)) * 4
        num1, _ = ss2tf(a - b @ k, b, c, np.zeros((1, 1)))
        assert numbers_match(float(np.max(np.abs(num1 - num0))), 0.0, rtol=0, atol=1e-8)
    return key == "keeps"
