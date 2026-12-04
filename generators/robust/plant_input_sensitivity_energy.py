"""Energy amplification at the plant input of a coupled loop (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Energy amplification at the plant input of a coupled loop",
    family="plant-input-sensitivity-energy", axis_a="A6", axis_b="B1",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"physical plant input": "disturbance injection location"}


def render(seed):
    rng = Random(seed)
    p, a = rng.sample(range(2, 10), 2)
    return (
        rf"A static two-channel plant reports $y_1=u_1+{p}u_2$, $y_2=u_2$. "
        rf"A controller has $\dot x={a}y_1$, $x(0)=0$. Disturbances enter at the "
        "physical plant input via $u_1=d_1-x$, $u_2=d_2$. Over all nonzero "
        r"real input pairs of finite energy on $[0,\infty)$, what is the supremum "
        r"of $\int_0^\infty(u_1^2+u_2^2)\,dt/\int_0^\infty(d_1^2+d_2^2)\,dt$? "
        "Give one integer.", (p, a)
    )


def solve_symbolic(params):
    p, a = params
    assert p > 1 and a > 0
    # Input sensitivity rows are [s/(s+a), -ap/(s+a)] and [0,1].
    # Frobenius norm squared is 1+(w^2+a^2*p^2)/(w^2+a^2),
    # maximal at DC. Rank one there makes this bound sharp in the limit.
    return 1+p*p


def solve_numeric(params):
    import numpy as np
    from verify._lib.answer import numbers_match

    p, a = params

    def peak(mixing):
        # Solve the original three phasor equations for (u1,u2,x)
        # with each disturbance channel excited in turn, including DC.
        omega = np.r_[0, a*np.geomspace(1e-5, 1e4, 161)]
        matrices = np.zeros((len(omega), 3, 3), dtype=complex)
        matrices[:, 0] = [1, 0, 1]
        matrices[:, 1] = [0, 1, 0]
        matrices[:, 2] = [-a, -a*mixing, 0]
        matrices[:, 2, 2] = 1j*omega
        rhs = np.broadcast_to(np.eye(3, 2), (len(omega), 3, 2))
        maps = np.linalg.solve(matrices, rhs)[:, :2, :]
        return np.linalg.svd(maps, compute_uv=False)[:, 0].max()**2

    value = peak(p)
    assert not numbers_match(value, peak(p+1), rtol=1e-8, atol=1e-9)
    return value
