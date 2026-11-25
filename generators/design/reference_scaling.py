"""Reference scaling with a sensor gain. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Reference scaling with a sensor gain",
    family="reference-prefilter-gain",
    axis_a="A8",
    axis_b="B5",
    axis_c="C2",
    axis_d="D1",
)
CONVENTIONS = {
    "zero initial state": "zero-state transfer",
    "unit step": "constant unit reference",
    "sensor": "feedback measures scaled output",
    "$Y(s)/U(s)=": "The displayed plant fixes the physical output y and input u.",
    "controller uses": "The feedback gain and subtraction occur after reference scaling.",
    "real prefilter gain": "N multiplies only the reference.",
    "tends to one": "The specification applies to the physical output.",
}


def render(seed):
    rng = Random(seed)
    a, k, h = rng.randint(2, 6), rng.randint(2, 5), rng.randint(2, 4)
    assert a + k * h > 0 and k > 0
    return (
        f"A continuous-time plant with zero initial state has $Y(s)/U(s)=1/(s+{a})$. "
        "The sensor reports $"
        f"{h}y$ and the controller uses $u={k}(Nr-{h}y)$. "
        "For a unit step in reference $r$, choose the real prefilter gain $N$ so the "
        "physical output $y$ tends to one. Give the exact dimensionless gain.",
        (a, k, h),
    )


def solve_symbolic(params):
    from fractions import Fraction

    a, k, h = params
    # Set the derivative to zero and y=r=1.
    return Fraction(a + k * h, k)


def solve_numeric(params):
    import control as ct

    from verify._lib.answer import numbers_match

    a, k, h = params
    closed = ct.feedback(k * ct.tf([1], [1, a]), h)
    assert max(ct.poles(closed).real) < 0
    gain = 1 / ct.dcgain(closed)
    assert numbers_match(float(ct.dcgain(gain * closed)), 1, rtol=0, atol=1e-12)
    return gain
