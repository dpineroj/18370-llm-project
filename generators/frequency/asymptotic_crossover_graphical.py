"""0 dB crossing of a straight-line Bode magnitude plot described in words.

Conventions: config/conventions.md. Graphical-reasoning pilot (asymptotic Bode).
"""

META = {
    "target_section": "q3",
    "topic": "Asymptotic Bode magnitude",
    "family": "asymptotic-crossover-graphical",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
    "sig_figs": 4,
}
CONVENTIONS = {
    "straight-line": "piecewise-linear asymptotic magnitude in dB versus log frequency",
    "4 significant figures": "answer rounded to four significant figures",
}

SEGMENTS = ((0, 1), (-20, 5), (-40, 50), (-60, None))


def render(seed):
    assert isinstance(seed, int)
    return (
        r"The straight-line (asymptotic) Bode magnitude plot of a loop transfer function, "
        r"in dB versus $\log_{10}\omega$ with $\omega$ in rad/s, is flat at $40$ dB for "
        r"$\omega\leq 1$; then has slope $-20$ dB/decade from $1$ to $5$ rad/s; then slope "
        r"$-40$ dB/decade from $5$ to $50$ rad/s; then slope $-60$ dB/decade above $50$ "
        r"rad/s. At what frequency does this straight-line plot cross $0$ dB? Give "
        r"$\omega$ in rad/s to 4 significant figures.",
        (40, SEGMENTS),
    )


def solve_symbolic(params):
    import sympy as sp

    level, segments = params
    mag = sp.Integer(10) ** sp.Rational(level, 20)  # absolute magnitude on the flat part
    # Walk the -20, -40, -60 segments in absolute-magnitude form |L| = c * w^(slope/20).
    c, lo = mag, sp.Integer(1)
    for slope, end in segments[1:]:
        power = sp.Rational(slope, 20)
        c = c * lo ** (-power)  # continuous at the segment start
        cross = c ** (-1 / power)  # c * w^power = 1
        if end is None or cross <= end:
            return cross
        c, lo = c * sp.Integer(end) ** power, sp.Integer(end)
    raise AssertionError("no crossing")


def solve_numeric(params):
    import math

    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    level, segments = params

    def db(w):
        x = math.log10(w)
        value, prev = float(level), 0.0
        for slope, end in segments[1:]:
            top = math.log10(end) if end else float("inf")
            seg_start = prev
            seg_end = min(x, top)
            if seg_end > seg_start:
                value += slope * (seg_end - seg_start)
            prev = top
            if x <= top:
                break
        return value

    assert numbers_match(db(1.0), float(level), atol=1e-12, rtol=0)
    return brentq(db, 1.0, 1e4, xtol=1e-14)
