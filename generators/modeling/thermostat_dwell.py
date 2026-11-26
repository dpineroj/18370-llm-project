"""Hysteresis feedback and minimum dwell time. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Hysteresis feedback and minimum dwell time",
    "family": "thermostat-dwell",
    "axis_a": "A10",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"switches instantaneously": "No timing lag or overshoot at a threshold."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized thermostat switches instantaneously at temperatures $-h$ "
        "and $+h$. It heats at constant rate 2 from the lower to the upper "
        "threshold and cools at constant rate 1 on the return. Require every "
        "complete on or off interval in the resulting cycle to last at least "
        f"{n} time units. Which integer half-widths $1\\leq h\\leq {n + 2}$ "
        "qualify? Give the integer set in increasing order.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(n, n + 1, n + 2)


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.integrate import solve_ivp

    allowed = []
    for h in range(1, n + 3):
        times = []
        for sign, speed in [(1, 2), (-1, 1)]:

            def hit(t, y, sign=sign, h=h):
                return y[0] - sign * h

            sol = solve_ivp(lambda t, y, v=sign * speed: [v], (0, 3 * h), [-sign * h], events=hit)
            times.append(sol.t_events[0][0])
        if min(times) > n or close(min(times), n):
            allowed.append(h)
    return sp.FiniteSet(*allowed)
